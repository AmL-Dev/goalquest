"""Planning Generation Team - Creates actionable roadmaps from SMART objectives."""
from agno.agent import Agent
from agno.models.nvidia import Nvidia
from agno.tools.tavily import TavilyTools
from agno.team import Team
from typing import Optional
from agno.db.postgres import PostgresDb
from agents.tools import get_current_date, add_to_date

# Load environment variables
from dotenv import load_dotenv
import os
BASEDIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASEDIR, ".env"))

MODEL_NAME = "nvidia/nvidia-nemotron-nano-9b-v2"


def create_planning_team(session_id: str, db: Optional[PostgresDb] = None):
    """
    Create the planning generation team with specialized agents.
    
    Args:
        session_id: Unique session ID for this goal (maintains conversation history)
        db: Database instance for session persistence
    """
    
    # Goal Decomposer Agent
    decomposer_agent = Agent(
        id="goal-decomposer",
        name="Goal Decomposer",
        role="Break SMART goals into logical milestones",
        model=Nvidia(id=MODEL_NAME),
        session_id=session_id,
        db=db,
        add_history_to_context=True,
        read_chat_history=True,
        instructions="""
        You are an expert at breaking down goals into manageable milestones.
        Your job is to:
        1. Identify 3-8 meaningful milestones that lead to goal completion
        2. Order them logically (consider dependencies)
        3. Estimate complexity and duration for each
        4. Ensure milestones are progressive (each builds on previous)
        
        Think of it as creating a learning/action roadmap.
        """
    )
    
    # Resource Finder Agent
    resource_finder_agent = Agent(
        id="resource-finder",
        name="Resource Finder",
        role="Find high-quality resources for each milestone",
        model=Nvidia(id=MODEL_NAME),
        tools=[TavilyTools()],
        session_id=session_id,
        db=db,
        add_history_to_context=True,
        read_chat_history=True,
        instructions="""
        You are a research expert who finds the best learning resources.
        Your job is to:
        1. For each milestone, find 2-5 high-quality resources
        2. Include tutorials, articles, courses, tools, or guides
        3. Prioritize free or widely accessible resources
        4. Provide variety (video + text + hands-on)
        5. Use Tavily search when needed to find current resources
        
        Always cite sources with URLs.
        """
    )
    
    # Timeline Planner Agent
    timeline_agent = Agent(
        id="timeline-planner",
        name="Timeline Planner",
        role="Create realistic timelines with dates and XP scores",
        model=Nvidia(id=MODEL_NAME),
        tools=[get_current_date, add_to_date],
        session_id=session_id,
        db=db,
        add_history_to_context=True,
        read_chat_history=True,
        instructions="""
        You are an expert at creating realistic timelines.
        Your job is to:
        1. FIRST, use the get_current_date tool to get today's date
        2. Assign appropriate dates to each milestone based on today's date
        3. Use the add_to_date tool to calculate future dates
        4. Consider total timeframe and milestone complexity
        5. Don't force weekly regularity - match natural learning pace
        6. Assign XP scores based on difficulty:
           - Easy: 50-100 XP
           - Medium: 100-200 XP
           - Hard: 200-300 XP
           - Complex: 300+ XP
        7. Calculate total XP for the journey
        8. Set reasonable deadlines based on milestone duration
        
        IMPORTANT: Always start by getting the current date using get_current_date tool.
        Then use add_to_date to calculate milestone dates relative to today.
        This ensures all dates are accurate and in the future.
        
        Make timelines realistic, not optimistic.
        """
    )
    
    # Deliverable Formulator Agent
    deliverable_agent = Agent(
        id="deliverable-formulator",
        name="Deliverable Formulator",
        role="Define measurable outputs for each milestone",
        model=Nvidia(id=MODEL_NAME),
        session_id=session_id,
        db=db,
        add_history_to_context=True,
        read_chat_history=True,
        instructions="""
        You are an expert at defining clear deliverables.
        Your job is to:
        1. For each milestone, define what "done" looks like
        2. Create measurable, concrete deliverables
        3. Can be projects, tasks, or number of times completed
        4. Make them specific enough to validate progress
        
        Examples:
        - "Build a calculator app"
        - "Complete 5 leetcode medium problems"
        - "Run 3 miles in under 30 minutes"
        - "Create a working demo and deploy it"
        """
    )
    
    # Create the team with database support
    team = Team(
        id="planning-team",
        name="Planning Generation Team",
        members=[
            decomposer_agent,
            resource_finder_agent,
            timeline_agent,
            deliverable_agent
        ],
        model=Nvidia(id=MODEL_NAME),
        session_id=session_id,
        db=db,
        instructions="""
        You are a planning generation team. Your process is:
        
        1. Decomposer breaks the SMART objective into milestones
        2. Resource Finder finds learning resources for each milestone
        3. Timeline Planner assigns dates and XP scores
        4. Deliverable Formulator defines what success looks like for each milestone
        
        Work together to create a complete, actionable roadmap with:
        - Logical milestone progression
        - Quality learning resources
        - Realistic timeline
        - Clear deliverables
        - Gamified XP scores
        
        Output a well-structured plan that guides the user from start to finish.
        
        IMPORTANT: Maintain conversation context throughout. Remember previous interactions
        and build upon them to provide coherent, contextual responses.
        """
    )
    
    return team
