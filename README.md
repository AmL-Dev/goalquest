# GoalQuest 🎯

> Transform vague ambitions into SMART objectives with actionable roadmaps

**GoalQuest** is an AI-powered personal mentor that helps anyone turn a vague idea into a clear, structured, and achievable plan. Built for the Nvidia Agents for Impact Hackathon [DCSE51260].

## 🎯 What It Does

1. **Clarifies Goals**: Engages in dialogue to understand your true intent, current level, and constraints
2. **Creates SMART Objectives**: Transforms your goal into Specific, Measurable, Achievable, Relevant, Time-bound objectives
3. **Generates Roadmaps**: Breaks down goals into milestones with resources, deliverables, timeline, and XP scores

## 🏗️ Architecture

The system uses **two specialized AI agent teams**:

### Team 1: Goal Clarification Team
- **Goal Analyzer**: Identifies what information is missing
- **Questionnaire Generator**: Creates targeted clarifying questions
- **SMART Formulator**: Converts clarified goals into SMART objectives

### Team 2: Planning Generation Team
- **Goal Decomposer**: Breaks goals into logical milestones
- **Resource Finder**: Finds high-quality learning resources (uses Tavily)
- **Timeline Planner**: Creates realistic timelines with dates and XP scores
- **Deliverable Formulator**: Defines measurable outputs for each milestone

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- UV package manager (recommended) or pip

### Installation

1. **Clone and setup**:
```bash
git clone <repo>
cd goalquest
```

2. **Install dependencies**:
```bash
# Using uv (recommended)
uv sync

# Or using pip
pip install -e .
```

3. **Setup environment variables**:
```bash
cp .env.example .env
# Edit .env and add your API keys:
# - OPENAI_API_KEY
# - TAVILY_API_KEY
```

4. **Run the API**:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## 📡 API Endpoints

### 1. Submit Goal
```bash
POST /api/goal/submit
{
  "goal": "I want to learn AI",
  "timeframe": "3 months"
}
```

### 2. Submit Questionnaire Answers
```bash
POST /api/goal/{goal_id}/questionnaire-response
{
  "answers": {
    "q1": "I'm a beginner",
    "q2": "I want to build AI apps"
  }
}
```

### 3. Get Goal Status
```bash
GET /api/goal/{goal_id}/status
```

### 4. Generate Plan
```bash
POST /api/goal/{goal_id}/generate-plan
```

### 5. Get Complete Plan
```bash
GET /api/goal/{goal_id}/plan
```

## 📊 Example Response

```json
{
  "smart_objective": "Build 3 AI-powered applications using Python and neural networks within 3 months, demonstrating proficiency in data preprocessing, model training, and deployment.",
  "milestones": [
    {
      "id": "m1",
      "title": "Learn Python fundamentals",
      "description": "Master Python basics, data structures, and libraries",
      "resources": [
        {"title": "Python Crash Course", "url": "...", "type": "tutorial"},
        {"title": "NumPy Tutorial", "url": "...", "type": "article"}
      ],
      "deliverable": "Complete 10 Python exercises",
      "due_date": "2024-02-15",
      "xp": 100
    }
  ],
  "total_xp": 800,
  "estimated_completion": "2024-04-01"
}
```

## 🛠️ Tech Stack

- **Framework**: FastAPI
- **AI Framework**: Agno (Nvidia AI Agents)
- **Models**: OpenAI GPT-4o, GPT-4o-mini
- **Search**: Tavily (web search for resources)
- **Package Management**: UV

## 📁 Project Structure

```
goalquest/
├── main.py                 # FastAPI application
├── models.py               # Pydantic data models
├── ARCHITECTURE.md        # Detailed architecture docs
├── agents/
│   ├── clarification_team.py  # Team 1: Goal clarification
│   └── planning_team.py       # Team 2: Plan generation
└── pyproject.toml         # Dependencies
```

## 🧪 Testing

### Quick Test
```bash
# Start the server first
python main.py

# In another terminal, run quick tests
python test_quick.py
```

### Comprehensive Test Suite
```bash
# Run full test suite (all endpoints + error cases)
python test_api.py
```

### Test Coverage
- ✅ Health check
- ✅ Goal submission
- ✅ Status retrieval
- ✅ Questionnaire handling
- ✅ Plan generation
- ✅ Complete workflow
- ✅ Error handling
- ✅ List all goals

## 🎯 Features

- ✅ Interactive goal clarification
- ✅ SMART objective formulation
- ✅ AI-powered resource discovery
- ✅ Gamified XP scoring
- ✅ Realistic timeline planning
- ✅ Clear deliverable definitions
- ✅ RESTful API for frontend integration
- ✅ Supabase database integration for conversation history

## 🔮 Future Enhancements

- Frontend dashboard
- Progress tracking
- Milestone completion validation
- Social sharing
- Community features

## 📝 License

MIT

## 🙏 Acknowledgments

Built for Nvidia Agents for Impact Hackathon [DCSE51260] using Agno AI framework.

