# GoalQuest Architecture

## Overview
GoalQuest transforms vague ambitions into SMART objectives with actionable roadmaps. The system uses two main agent teams to guide users from goal ideation to structured planning.

## Architecture

### Team 1: Goal Clarification Team
**Purpose**: Transform vague goals into clear, SMART objectives through interactive questioning.

**Agents**:
1. **Goal Analyzer Agent**
   - Role: Analyze incoming goals for ambiguity, specificity, and completeness
   - Capabilities: 
     - Identifies what information is missing
     - Determines if a questionnaire is needed
     - Assesses current understanding level
   - Tool: None (pure reasoning)

2. **Questionnaire Generator Agent**
   - Role: Create personalized questions to clarify goals
   - Capabilities:
     - Generates 3-5 targeted questions based on goal type
     - Adapts to different domains (learning, fitness, projects, etc.)
   - Tool: None (pure reasoning)

3. **SMART Objective Formulator Agent**
   - Role: Convert clarified information into SMART objectives
   - Capabilities:
     - Rephrases goals to be Specific, Measurable, Achievable, Relevant, Time-bound
     - Creates an editable SMART objective statement
     - Ensures all SMART criteria are met
   - Tool: None (pure reasoning)

**Flow**:
1. User submits goal + optional timeframe
2. Goal Analyzer evaluates completeness
3. If unclear → Questionnaire Generator creates questions → User answers
4. If clear → Direct to SMART Formulator
5. SMART Formulator outputs an editable objective

---

### Team 2: Planning Generation Team
**Purpose**: Generate actionable roadmap from SMART objectives.

**Agents**:
1. **Goal Decomposer Agent**
   - Role: Break SMART goals into logical milestones
   - Capabilities:
     - Identifies 3-8 meaningful milestones
     - Orders milestones logically
     - Estimates complexity and dependencies
   - Tool: None (pure reasoning)

2. **Resource Finder Agent**
   - Role: Find relevant resources for each milestone
   - Capabilities:
     - Searches for tutorials, guides, articles, tools
     - Curates high-quality resources
     - Provides 2-5 resources per milestone
   - Tool: **TavilyTools** (web search)

3. **Timeline Planner Agent**
   - Role: Create realistic timeline with dates and XP scores
   - Capabilities:
     - Assigns dates to milestones (not necessarily weekly)
     - Calculates XP based on task complexity
     - Handles irregular timing
   - Tool: None (pure reasoning)

4. **Deliverable Formulator Agent**
   - Role: Define expected outputs for each milestone
   - Capabilities:
     - Creates measurable deliverables
     - Can be tasks, projects, or repetitions
   - Tool: None (pure reasoning)

**Flow**:
1. User confirms SMART objective
2. All agents work in parallel on their aspects
3. Output: Complete roadmap with milestones, resources, dates, deliverables, XP

---

## API Design

### Endpoints

#### 1. Submit Initial Goal
`POST /api/goal/submit`
```json
Request: {
  "goal": "I want to learn AI",
  "timeframe": "3 months" (optional)
}

Response: {
  "goal_id": "uuid",
  "status": "pending_clarification",
  "needs_questionnaire": true,
  "questionnaire": [...] // if needed
}
```

#### 2. Submit Questionnaire Answers
`POST /api/goal/{goal_id}/questionnaire-response`
```json
Request: {
  "answers": {
    "question1": "answer1",
    "question2": "answer2"
  }
}

Response: {
  "status": "objective_ready",
  "smart_objective": "SMART objective text"
}
```

#### 3. Get Current Status
`GET /api/goal/{goal_id}/status`
```json
Response: {
  "status": "objective_ready", // or "planning", "plan_ready"
  "smart_objective": "...",
  "plan": null // or full plan if ready
}
```

#### 4. Generate Plan
`POST /api/goal/{goal_id}/generate-plan`
```json
Response: {
  "status": "plan_ready",
  "plan": {
    "smart_objective": "...",
    "milestones": [
      {
        "id": "m1",
        "title": "Learn Python basics",
        "description": "...",
        "resources": [...],
        "deliverable": "Build a calculator app",
        "due_date": "2024-02-15",
        "xp": 100
      }
    ]
  }
}
```

#### 5. Get Full Plan
`GET /api/goal/{goal_id}/plan`
```json
Response: {
  "smart_objective": "...",
  "milestones": [...],
  "total_xp": 500,
  "estimated_completion": "2024-04-01"
}
```

---

## Data Models

### Goal
```python
{
  "id": "uuid",
  "original_goal": "string",
  "timeframe": "string",
  "status": "pending_clarification" | "objective_ready" | "planning" | "plan_ready",
  "questionnaire": [...] | None,
  "smart_objective": "string" | None,
  "plan": Plan | None
}
```

### Plan
```python
{
  "smart_objective": "string",
  "milestones": [Milestone],
  "total_xp": int,
  "estimated_completion": "date"
}
```

### Milestone
```python
{
  "id": "string",
  "title": "string",
  "description": "string",
  "resources": [Resource],
  "deliverable": "string",
  "due_date": "date",
  "xp": int,
  "completed": bool
}
```

### Resource
```python
{
  "title": "string",
  "url": "string",
  "type": "tutorial" | "article" | "tool" | "video",
  "description": "string"
}
```

---

## Implementation Strategy

Given the 2-hour constraint:

1. **FastAPI Backend** - Simple, fast API
2. **Agent Teams** - Two teams, modular agents
3. **In-Memory Storage** - Use dict for simplicity (no DB)
4. **Minimal UI Integration** - API-first approach
5. **Environment Variables** - For API keys (TAVILY_API_KEY, OPENAI_API_KEY)

Key files:
- `main.py` - FastAPI app
- `agents/clarification_team.py` - Team 1
- `agents/planning_team.py` - Team 2
- `models.py` - Data models
- `.env.example` - Environment template


