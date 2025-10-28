"""Data models for GoalQuest API."""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel
from enum import Enum


class GoalStatus(str, Enum):
    PENDING_CLARIFICATION = "pending_clarification"
    OBJECTIVE_READY = "objective_ready"
    PLANNING = "planning"
    PLAN_READY = "plan_ready"


class ResourceType(str, Enum):
    TUTORIAL = "tutorial"
    ARTICLE = "article"
    TOOL = "tool"
    VIDEO = "video"
    COURSE = "course"


class Resource(BaseModel):
    title: str
    url: str
    type: ResourceType
    description: Optional[str] = ""


class Milestone(BaseModel):
    id: str
    title: str
    description: str
    resources: List[Resource]
    deliverable: str
    due_date: str  # ISO format date
    xp: int
    completed: bool = False


class Plan(BaseModel):
    smart_objective: str
    milestones: List[Milestone]
    total_xp: int
    estimated_completion: str


class QuestionType(str, Enum):
    TEXT = "text"  # Free text answer
    MULTIPLE_CHOICE = "multiple_choice"  # Checkboxes
    SINGLE_CHOICE = "single_choice"  # Radio buttons
    SLIDER = "slider"  # Number slider
    TEXTAREA = "textarea"  # Long text answer


class Question(BaseModel):
    id: int
    question: str
    type: QuestionType = QuestionType.TEXT  # Default to text
    options: Optional[List[str]] = None  # For multiple/single choice
    min_value: Optional[int] = None  # For slider
    max_value: Optional[int] = None  # For slider
    placeholder: Optional[str] = None  # Helper text
    required: bool = True


class Goal(BaseModel):
    id: str
    original_goal: str
    timeframe: Optional[str] = None
    status: GoalStatus
    questionnaire: Optional[List[Question]] = None
    answers: Optional[dict] = None
    smart_objective: Optional[str] = None
    plan: Optional[Plan] = None
    created_at: str


# API Request/Response Models
class SubmitGoalRequest(BaseModel):
    goal: str
    timeframe: Optional[str] = None


class SubmitGoalResponse(BaseModel):
    goal_id: str
    status: GoalStatus
    needs_questionnaire: bool
    questionnaire: Optional[List[Question]] = None
    smart_objective: Optional[str] = None


class QuestionnaireResponse(BaseModel):
    answers: dict


class PlanResponse(BaseModel):
    status: GoalStatus
    plan: Optional[Plan] = None
    smart_objective: Optional[str] = None

