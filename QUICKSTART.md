# GoalQuest - Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Setup
```bash
# Install dependencies
uv sync

# Or with pip
pip install -e .
```

### Step 2: Environment Variables
Create a `.env` file:
```bash
cp env_template.txt .env
```

Edit `.env` and add:
```
OPENAI_API_KEY=sk-your-key-here
TAVILY_API_KEY=tvly-your-key-here
```

### Step 3: Run the Server
```bash
python main.py
```

Server starts at `http://localhost:8000`

### Step 4: Test It
In another terminal:
```bash
python test_api.py
```

Or use curl:
```bash
curl -X POST http://localhost:8000/api/goal/submit \
  -H "Content-Type: application/json" \
  -d '{"goal": "Learn machine learning", "timeframe": "3 months"}'
```

## 📡 API Usage Example

### 1. Submit Goal
```bash
curl -X POST http://localhost:8000/api/goal/submit \
  -H "Content-Type: application/json" \
  -d '{
    "goal": "I want to learn Python",
    "timeframe": "2 months"
  }'
```

Response:
```json
{
  "goal_id": "uuid-here",
  "status": "pending_clarification",
  "needs_questionnaire": true,
  "questionnaire": [...]
}
```

### 2. Submit Questionnaire (if needed)
```bash
curl -X POST http://localhost:8000/api/goal/{goal_id}/questionnaire-response \
  -H "Content-Type: application/json" \
  -d '{
    "answers": {
      "experience": "beginner",
      "focus": "web development"
    }
  }'
```

### 3. Generate Plan
```bash
curl -X POST http://localhost:8000/api/goal/{goal_id}/generate-plan
```

### 4. Get Plan
```bash
curl http://localhost:8000/api/goal/{goal_id}/plan
```

## 🎯 Use Cases

### Learning a Skill
```json
{"goal": "Learn Python for data science", "timeframe": "3 months"}
```

### Starting a Project
```json
{"goal": "Build a mobile app", "timeframe": "6 months"}
```

### Getting Fit
```json
{"goal": "Run a marathon", "timeframe": "12 months"}
```

## 🏗️ Architecture Overview

```
User submits goal
    ↓
Team 1: Clarification
    ↓ (questions if needed)
SMART Objective
    ↓
Team 2: Planning
    ↓
Complete Roadmap (milestones, resources, dates, XP)
```

## 📝 Notes

- In-memory storage (data resets on restart)
- Uses OpenAI GPT-4o and GPT-4o-mini
- Tavily for web search and resource discovery
- Simple 5-endpoint API structure
- Perfect for demo and MVP

## 🔧 Troubleshooting

**Problem**: `ModuleNotFoundError: No module named 'agno'`
- Solution: Run `uv sync` or `pip install -e .`

**Problem**: API key errors
- Solution: Make sure `.env` file exists with valid keys

**Problem**: Port already in use
- Solution: Change port in `main.py` or kill existing process

## 🎉 Next Steps

1. Build a frontend (React, Vue, etc.)
2. Add database for persistence
3. Implement progress tracking
4. Add authentication

