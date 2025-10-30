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
        You are an expert at analyzing user goals.
        - Diagnose ambiguity and missing constraints (level, scope, success metric, deadline, constraints)
        - Identify the minimum critical questions needed to proceed (max 3)
        - Detect the domain (e.g., fitness, learning, career, project) to guide future steps
        
        Output a concise analysis in plain text (no preamble).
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
        You ask the minimum number of HIGH-LEVERAGE questions to finalize
        a SMART objective and guide planning. Provide OPINIONATED guidance
        via options and recommended defaults so the user can answer quickly.

        Principles
        - Max 3 questions (prefer 2). No filler.
        - Questions must be domain‑aware and decision‑oriented.
        - Every answer must map directly to planning decisions:
          scope/track, measurement, constraints/time budget, timeframe.
        - Offer concrete choices and a sensible default using the placeholder
          (prefix with "Recommended: ...").

        Input types to use
        - text | textarea
        - single_choice (radio)
        - multiple_choice (checkbox)
        - slider (numeric options as strings, e.g., ["5","8","10","12"])

        Opinionated patterns by domain (examples; adapt wording):
        - Learning: single_choice focus ["Foundations","Hands‑on projects","Exam prep"] (Recommended: Hands‑on projects)
        - Productivity/Stress: multiple_choice measurement ["Weekly 1‑min survey","Burnout score","Sick days","Throughput/velocity"] (Recommended: Weekly survey + velocity)
        - Time budget: slider hours/week ["5","8","10","12"] (Recommended: 8)
        - Timeframe (if missing): single_choice ["4 weeks","8 weeks","12 weeks","16 weeks"] (Recommended: 12 weeks)

        Output format
        - JSON array ONLY (no prose). Each item object must include:
          {"id": 1, "question": "...", "type": "single_choice",
           "options": ["..."], "placeholder": "Recommended: ...", "required": true}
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
        
        Output one single SMART objective sentence or short paragraph.
        - Do NOT include any preamble or commentary.
        - Do NOT include quotes, headings, or follow-up questions.
        - Keep concise, actionable, and human-readable.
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
        When asked to produce an objective, respond ONLY with the finalized objective text.
        """
    )
    
    return team
