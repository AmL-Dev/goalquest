"""Goal Clarification Team - Transforms vague goals into SMART objectives."""
from agno.agent import Agent
from agno.models.nvidia import Nvidia
from agno.tools.tavily import TavilyTools
from agno.team import Team
from typing import Optional
from agno.db.postgres import PostgresDb

# Load environment variables
from dotenv import load_dotenv
import os
BASEDIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASEDIR, ".env"))

MODEL_NAME = "nvidia/nvidia-nemotron-nano-9b-v2"


def create_clarification_team(session_id: str, db: Optional[PostgresDb] = None):
    """
    Create the goal clarification team with specialized agents.
    
    Args:
        session_id: Unique session ID for this goal (maintains conversation history)
        db: Database instance for session persistence
    """
    
    # Goal Analyzer Agent
    analyzer_agent = Agent(
        id="goal-analyzer",
        name="Goal Analyzer",
        role="Analyze goals for ambiguity and determine what information is missing",
        model=Nvidia(id=MODEL_NAME),
        session_id=session_id,
        db=db,
        add_history_to_context=True,
        read_chat_history=True,
        instructions="""
        You are an expert at analyzing goals and identifying gaps in information.
        Your job is to:
        1. Evaluate if a goal is clear and actionable
        2. Identify what specific information is missing
        3. Determine if questions are needed or if the goal can proceed directly to SMART formulation
        
        Respond with a clear assessment and specific questions if needed.
        """
    )
    
    # Questionnaire Generator Agent
    questionnaire_agent = Agent(
        id="questionnaire-generator",
        name="Questionnaire Generator",
        role="Create personalized questions to clarify user goals",
        model=Nvidia(id=MODEL_NAME),
        session_id=session_id,
        db=db,
        add_history_to_context=True,
        read_chat_history=True,
        instructions="""
        You are a skilled mentor who asks thoughtful questions to understand goals deeply.
        Create 3-5 targeted questions that help understand:
        - Current knowledge/experience level
        - Specific desired outcomes
        - Constraints and resources available
        - Motivation and context
        
        For each question, specify:
        - id: sequential number (1, 2, 3, etc.)
        - question: the question text
        - type: "text" (free answer), "multiple_choice" (checkboxes), "single_choice" (radio), "slider" (number range), or "textarea" (long text)
        - options: array of choices (for multiple/single choice or slider range)
        - placeholder: optional helper text
        
        Example for multiple choice:
        {{"id": 1, "question": "What areas do you want to focus on?", "type": "multiple_choice", "options": ["Data Science", "Web Development", "Automation"], "placeholder": "Select all that apply"}}
        
        Example for slider:
        {{"id": 2, "question": "How many hours per week can you commit?", "type": "slider", "options": [5, 10, 15, 20], "placeholder": "Select hours per week"}}
        
        Format questions as a JSON array.
        """
    )
    
    # SMART Objective Formulator Agent
    smart_formulator_agent = Agent(
        id="smart-formulator",
        name="SMART Objective Formulator",
        role="Convert clarified goals into SMART objectives",
        model=Nvidia(id=MODEL_NAME),
        session_id=session_id,
        db=db,
        add_history_to_context=True,
        read_chat_history=True,
        instructions="""
        You are an expert at creating SMART objectives.
        
        SMART stands for:
        - Specific: Clear and well-defined
        - Measurable: Can track progress
        - Achievable: Realistic given constraints
        - Relevant: Aligned with user's true intention
        - Time-bound: Has clear deadline
        
        Create a single, well-formulated SMART objective that captures the user's clarified goal.
        Make it editable and actionable.
        """
    )
    
    # Create the team with database support
    team = Team(
        id="clarification-team",
        name="Goal Clarification Team",
        members=[analyzer_agent, questionnaire_agent, smart_formulator_agent],
        model=Nvidia(id=MODEL_NAME),
        session_id=session_id,
        db=db,
        instructions="""
        You are a goal clarification team. Your process is:
        
        1. Analyzer evaluates if the goal needs clarification
        2. If yes, Questionnaire Generator creates targeted questions
        3. If no or after getting answers, SMART Formulator creates the objective
        
        Work together to transform vague goals into clear, actionable SMART objectives.
        Be thorough but efficient.
        
        IMPORTANT: Maintain conversation context throughout. Remember previous interactions
        and build upon them to provide coherent, contextual responses.
        """
    )
    
    return team
