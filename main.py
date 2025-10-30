"""
GoalQuest API - Main FastAPI application

This API provides endpoints for transforming vague goals into SMART objectives
and generating actionable roadmaps through AI-powered agent teams.
"""
import os
import uuid
import json
import re
from datetime import datetime, timedelta
from typing import Dict
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from models import (
    SubmitGoalRequest, SubmitGoalResponse, QuestionnaireResponse, PlanResponse,
    Goal, GoalStatus, Plan
)
from agents.clarification_team import create_clarification_team
from agents.planning_team import create_planning_team
from database import get_db_instance

# Load environment variables
BASEDIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASEDIR, ".env"))

# In-memory storage for goal metadata
# Conversation history is stored in Supabase
goals_db: Dict[str, Goal] = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize and cleanup resources."""
    # Initialize database connection
    try:
        app.state.db = get_db_instance()
        print("✅ Connected to Supabase database")
    except Exception as e:
        print(f"⚠️  Warning: Could not connect to database: {e}")
        print("   Continuing without database (conversation history will not persist)")
        app.state.db = None
    
    yield
    # Cleanup (if needed)


# Create FastAPI app
app = FastAPI(
    title="GoalQuest API",
    description="AI-powered personal mentor to transform goals into actionable plans",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"message": "GoalQuest API", "status": "healthy"}


@app.post("/api/goal/submit", response_model=SubmitGoalResponse)
async def submit_goal(request: SubmitGoalRequest):
    """
    Submit an initial goal for processing.
    
    This endpoint receives the user's vague goal and triggers the clarification team
    to determine if more information is needed or if a SMART objective can be created.
    """
    # Generate unique goal ID
    goal_id = str(uuid.uuid4())
    

    print("--------------------------------")
    print("Goal:")
    print(request.goal)
    print("Timeframe:")
    print(request.timeframe)
    print("Goal ID:")
    print(goal_id)
    print("--------------------------------")

    # Store initial goal
    goal = Goal(
        id=goal_id,
        original_goal=request.goal,
        timeframe=request.timeframe,
        status=GoalStatus.PENDING_CLARIFICATION,
        created_at=datetime.now().isoformat()
    )
    goals_db[goal_id] = goal
    
    # Create unique session ID for this goal (maintains conversation history)
    session_id = f"goal_{goal_id}"
    db = getattr(app.state, 'db', None)
    
    # Run clarification team to analyze the goal
    try:
        # Create team with session for this specific goal
        clarification_team = create_clarification_team(session_id=session_id, db=db)
        clarification_prompt = f"""
        Analyze this goal and determine if it needs clarification:
        
        Goal: {request.goal}
        {"Timeframe: " + request.timeframe if request.timeframe else "No timeframe specified"}
        
        Determine:
        1. Is this goal clear and actionable enough to create a SMART objective directly?
        2. If not, what questions should we ask? Generate 3-5 targeted questions in JSON format
        3. If yes, create the SMART objective now.
        
        Respond with a JSON object in this exact format:
        {{
          "needs_questionnaire": true/false,
          "questions": [
            {{
              "id": 1,
              "question": "question text here",
              "type": "text",
              "placeholder": "optional helper text"
            }}
          ] or null,
          "smart_objective": "SMART objective string" or null
        }}
        
        For question types, use:
        - "text": Simple text input
        - "textarea": Multi-line text input for longer answers
        - "multiple_choice": Select multiple options (needs "options" array)
        - "single_choice": Select one option (needs "options" array)
        - "slider": Number range (needs "options" array with min/max values)
        
        Example with options:
        {{
          "id": 2,
          "question": "What is your learning style?",
          "type": "single_choice",
          "options": ["Visual", "Hands-on", "Reading", "Video"],
          "placeholder": "Select your preferred method"
        }}
        
        IMPORTANT: Output ONLY valid JSON, no additional text before or after.
        """
        
        response = clarification_team.run(clarification_prompt)
        content = response.content
        
        print("--------------------------------")
        print("Response Content:")
        print(content)
        print("--------------------------------")
        
        # Remove excessive debug logs for production
        # (keeping only essential ones)

        # Parse JSON from the response content
        try:
            # Simple approach: try to extract JSON from the content
            parsed_data = None
            json_str = content
            
            # Try to find JSON block (between ```json and ```)
            if "```json" in content:
                match = re.search(r'```json\s*(\{.*?\})\s*```', content, re.DOTALL)
                if match:
                    json_str = match.group(1)
                else:
                    # Fall back to finding JSON between first { and last }
                    start = content.find('{')
                    if start >= 0:
                        # Count braces to find matching }
                        brace_count = 0
                        end = start
                        for i in range(start, len(content)):
                            if content[i] == '{':
                                brace_count += 1
                            elif content[i] == '}':
                                brace_count -= 1
                                if brace_count == 0:
                                    end = i
                                    break
                        if end > start:
                            json_str = content[start:end+1]
            else:
                # Look for JSON object
                match = re.search(r'\{.*"needs_questionnaire".*\}', content, re.DOTALL)
                if match:
                    json_str = match.group(0)
            
            # Parse the JSON
            parsed_data = json.loads(json_str)
            
            needs_questionnaire = parsed_data.get("needs_questionnaire", False)
            smart_objective = parsed_data.get("smart_objective")
            questions_data = parsed_data.get("questions", [])
            
            # Convert questions to proper Question objects
            questions = None
            if questions_data and needs_questionnaire:
                from models import Question, QuestionType
                questions = []
                for idx, q in enumerate(questions_data):
                    question_type = q.get("type", "text")
                    # Ensure question_type is valid QuestionType
                    if question_type not in [qt.value for qt in QuestionType]:
                        question_type = "text"
                    
                    # Convert options to list of strings (required by Question model)
                    # This handles cases where AI returns numeric values (e.g., slider with [5, 10, 15, 20])
                    # or string values (e.g., multiple choice with ["Option 1", "Option 2"])
                    options = None
                    if "options" in q and q["options"]:
                        options = [str(opt) for opt in q["options"]]
                    
                    question_obj = Question(
                        id=q.get("id", idx + 1),
                        question=q.get("question", ""),
                        type=QuestionType(question_type),
                        options=options,
                        placeholder=q.get("placeholder") if "placeholder" in q else None,
                        required=q.get("required", True)
                    )
                    questions.append(question_obj)
            
            response_data = SubmitGoalResponse(
                goal_id=goal_id,
                status=GoalStatus.PENDING_CLARIFICATION if needs_questionnaire else GoalStatus.OBJECTIVE_READY,
                needs_questionnaire=needs_questionnaire,
                questionnaire=questions,
                smart_objective=smart_objective
            )
            
            return response_data
            
        except json.JSONDecodeError as e:
            print(f"JSON Parse Error: {e}")
            # Fallback to simple parsing
            needs_questionnaire = "needs_questionnaire" in content and "true" in content.lower()
            
            return SubmitGoalResponse(
                goal_id=goal_id,
                status=GoalStatus.PENDING_CLARIFICATION if needs_questionnaire else GoalStatus.OBJECTIVE_READY,
                needs_questionnaire=needs_questionnaire,
                questionnaire=None,
                smart_objective=None
            )
        except Exception as e:
            print(f"ERROR: {type(e).__name__}: {str(e)}")
            import traceback
            traceback.print_exc()
            raise HTTPException(status_code=500, detail=f"Error parsing response: {str(e)}")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing goal: {str(e)}")


@app.post("/api/goal/{goal_id}/questionnaire-response")
async def submit_questionnaire_response(goal_id: str, request: QuestionnaireResponse):
    """
    Submit answers to the clarification questionnaire.
    
    After receiving questionnaire answers, the clarification team creates
    a SMART objective from the clarified information.
    """
    if goal_id not in goals_db:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    goal = goals_db[goal_id]
    goal.answers = request.answers
    goal.status = GoalStatus.PENDING_CLARIFICATION  # Still processing
    
    # Create session ID for this goal (uses same session as before)
    session_id = f"goal_{goal_id}"
    db = getattr(app.state, 'db', None)
    clarification_team = create_clarification_team(session_id=session_id, db=db)
    
    # Create prompt with goal and answers
    clarification_prompt = f"""
    Based on this goal and the user's answers, create a SMART objective:
    
    Original Goal: {goal.original_goal}
    Timeframe: {goal.timeframe or 'No timeframe specified'}
    
    User Answers:
    {request.answers}
    
    Create a clear, actionable SMART objective that is Specific, Measurable, 
    Achievable, Relevant, and Time-bound.
    """
    
    try:
        response = clarification_team.run(clarification_prompt)
        smart_objective = response.content
        
        # Update goal with SMART objective
        goal.smart_objective = smart_objective
        goal.status = GoalStatus.OBJECTIVE_READY
        goals_db[goal_id] = goal
        
        return PlanResponse(
            status=goal.status,
            smart_objective=smart_objective
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating SMART objective: {str(e)}")


@app.get("/api/goal/{goal_id}/status")
async def get_goal_status(goal_id: str):
    """Get the current status and SMART objective for a goal."""
    if goal_id not in goals_db:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    goal = goals_db[goal_id]
    
    return {
        "status": goal.status,
        "smart_objective": goal.smart_objective,
        "plan": goal.plan.dict() if goal.plan else None
    }


@app.post("/api/goal/{goal_id}/generate-plan")
async def generate_plan(goal_id: str):
    """
    Generate the full plan from the SMART objective.
    
    This endpoint triggers the planning team to:
    1. Decompose the goal into milestones
    2. Find resources for each milestone
    3. Create timeline with dates and XP scores
    4. Define deliverables
    
    Returns a complete roadmap.
    """
    if goal_id not in goals_db:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    goal = goals_db[goal_id]
    
    if not goal.smart_objective:
        raise HTTPException(
            status_code=400, 
            detail="SMART objective must be created before generating a plan"
        )
    
    # Update status to planning
    goal.status = GoalStatus.PLANNING
    goals_db[goal_id] = goal
    
    # Create session ID for this goal (uses same session as before for context)
    session_id = f"goal_{goal_id}"
    db = getattr(app.state, 'db', None)
    planning_team = create_planning_team(session_id=session_id, db=db)
    
    # Create planning prompt
    today_str = datetime.now().date().isoformat()
    planning_prompt = f"""
    Create a complete roadmap for this SMART objective:
    
    {goal.smart_objective}
    {"Target timeframe: " + goal.timeframe if goal.timeframe else ""}
    
    Your task:
    1. Break this into 3-8 logical, sequential milestones
    2. For each milestone, provide title, description, resources, deliverable, due_date, xp
    3. Use Tavily search tools to find real, current learning resources
    4. Assign XP: Easy=50-100, Medium=100-200, Hard=200-300, Complex=300+
    5. Set realistic due dates based on difficulty and timeframe
    6. Calculate total XP
    
    Date rules:
    - Today's date is {today_str}
    - All dates MUST be in the future and formatted as ISO YYYY-MM-DD
    - If no timeframe is given, assume a 12-week journey starting today
    - "estimated_completion" MUST equal the due_date of the last milestone
    
    Output ONLY a JSON object with this structure (no markdown, no explanation):
    {{
      "milestones": [
        {{
          "title": "Milestone 1: Learn Basics",
          "description": "Master fundamental concepts",
          "resources": [
            {{"title": "Python Tutorial", "url": "https://example.com", "type": "tutorial"}},
            {{"title": "Documentation", "url": "https://docs.python.org", "type": "article"}}
          ],
          "deliverable": "Complete 10 exercises",
          "due_date": "YYYY-MM-DD",
          "xp": 100
        }}
      ],
      "total_xp": 500,
      "estimated_completion": "YYYY-MM-DD"
    }}
    
    Return ONLY the JSON object, nothing else.
    """
    
    try:
        response = planning_team.run(planning_prompt)
        plan_content = response.content
        
        print("--------------------------------")
        print("Planning Response:")
        print(plan_content)
        print("--------------------------------")
        
        # Parse the JSON response from planning team
        try:
            # Extract JSON from the content
            json_str = plan_content
            
            # Try to find JSON block
            if "```json" in plan_content:
                match = re.search(r'```json\s*(\{.*?\})\s*```', plan_content, re.DOTALL)
                if match:
                    json_str = match.group(1)
            else:
                # Find JSON object
                match = re.search(r'\{.*\}', plan_content, re.DOTALL)
                if match:
                    json_str = match.group(0)
            
            # Parse the JSON
            parsed_data = json.loads(json_str)
            
            # Extract milestones
            from models import Milestone, Resource
            
            milestones_list = []
            total_xp = 0
            
            if "milestones" in parsed_data and parsed_data["milestones"]:
                for idx, m in enumerate(parsed_data["milestones"]):
                    # Convert resources to Resource objects
                    resources_list = []
                    for r in m.get("resources", []):
                        from models import ResourceType
                        try:
                            resource_type = ResourceType(r.get("type", "article"))
                        except:
                            resource_type = ResourceType.ARTICLE
                        
                        resources_list.append(Resource(
                            title=r.get("title", "Resource"),
                            url=r.get("url", ""),
                            type=resource_type,
                            description=r.get("description", "")
                        ))
                    
                    milestone_obj = Milestone(
                        id=f"m{idx+1}",
                        title=m.get("title", f"Milestone {idx+1}"),
                        description=m.get("description", ""),
                        resources=resources_list,
                        deliverable=m.get("deliverable", ""),
                        due_date=m.get("due_date", ""),
                        xp=m.get("xp", 100),
                        completed=False
                    )
                    milestones_list.append(milestone_obj)
                    total_xp += milestone_obj.xp
            
            # Determine estimated completion date
            est = parsed_data.get("estimated_completion")
            if not est and milestones_list:
                est = milestones_list[-1].due_date
            if not est:
                est = (datetime.now().date() + timedelta(weeks=12)).isoformat()
            
            # Create plan
            plan = Plan(
                smart_objective=goal.smart_objective,
                milestones=milestones_list,
                total_xp=total_xp,
                estimated_completion=est
            )
            
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Error parsing plan JSON: {e}")
            # Create empty plan as fallback with realistic completion date
            est_date = (datetime.now().date() + timedelta(weeks=12)).isoformat()
            plan = Plan(
                smart_objective=goal.smart_objective,
                milestones=[],
                total_xp=0,
                estimated_completion=est_date
            )
        
        goal.plan = plan
        goal.status = GoalStatus.PLAN_READY
        goals_db[goal_id] = goal
        
        return PlanResponse(
            status=goal.status,
            plan=plan
        )
    
    except Exception as e:
        goal.status = GoalStatus.OBJECTIVE_READY  # Revert status on error
        goals_db[goal_id] = goal
        raise HTTPException(status_code=500, detail=f"Error generating plan: {str(e)}")


@app.get("/api/goal/{goal_id}/plan")
async def get_plan(goal_id: str):
    """Get the complete plan for a goal (if ready)."""
    if goal_id not in goals_db:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    goal = goals_db[goal_id]
    
    if not goal.plan:
        raise HTTPException(status_code=404, detail="Plan not yet generated")
    
    return {
        "smart_objective": goal.smart_objective,
        "milestones": [m.dict() for m in goal.plan.milestones],
        "total_xp": goal.plan.total_xp,
        "estimated_completion": goal.plan.estimated_completion
    }


@app.get("/api/goals")
async def list_goals():
    """List all goals (for debugging/admin)."""
    return {
        "goals": [
            {
                "id": g.id,
                "original_goal": g.original_goal,
                "status": g.status,
                "created_at": g.created_at
            }
            for g in goals_db.values()
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

