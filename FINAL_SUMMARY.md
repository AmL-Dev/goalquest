# 🏆 GoalQuest - Hackathon Submission Summary

## Project Overview

**GoalQuest** transforms vague ambitions into SMART objectives with actionable roadmaps, powered by AI agent teams built on NVIDIA's Agno framework.

### The Problem We Solve

Most people have ambitious goals but struggle to:
- Clarify what they actually want to achieve
- Break down goals into manageable steps
- Find the right learning resources
- Create realistic timelines
- Stay motivated throughout the journey

### Our Solution

GoalQuest acts as an AI mentor that:
1. **Clarifies** vague goals through intelligent questioning
2. **Creates** SMART objectives (Specific, Measurable, Achievable, Relevant, Time-bound)
3. **Generates** complete roadmaps with milestones, resources, dates, and XP scores
4. **Gamifies** the journey with progress tracking

## Technical Architecture

### Two Specialized AI Agent Teams

#### Team 1: Goal Clarification Team
- **Goal Analyzer**: Evaluates goal clarity and identifies gaps
- **Questionnaire Generator**: Creates personalized clarifying questions
- **SMART Formulator**: Converts clarified goals into actionable SMART objectives
- **Model**: GPT-4o (orchestration) + GPT-4o-mini (individual agents)

#### Team 2: Planning Generation Team
- **Goal Decomposer**: Breaks goals into 3-8 logical milestones
- **Resource Finder**: Uses Tavily to find high-quality learning resources
- **Timeline Planner**: Creates realistic timelines with XP scores
- **Deliverable Formulator**: Defines measurable outputs for each milestone
- **Model**: GPT-4o (orchestration) + GPT-4o-mini (individual agents)

### API Design (RESTful, 5 endpoints)

1. `POST /api/goal/submit` - Start the journey
2. `POST /api/goal/{id}/questionnaire-response` - Interactive clarification
3. `GET /api/goal/{id}/status` - Check progress
4. `POST /api/goal/{id}/generate-plan` - Generate roadmap
5. `GET /api/goal/{id}/plan` - Get complete plan

## Key Features

✅ **Intelligent Clarification**: Asks targeted questions to understand true intent  
✅ **SMART Objectives**: Transforms goals into actionable, measurable objectives  
✅ **AI Resource Discovery**: Uses Tavily to find current, high-quality resources  
✅ **Realistic Timelines**: Not just weekly - adapts to task complexity  
✅ **Gamified XP System**: Motivates users with progress scoring  
✅ **Clear Deliverables**: Defines what "done" looks like at each milestone  
✅ **RESTful API**: Clean, simple integration for any frontend  
✅ **Agent Coordination**: Teams work together autonomously  

## Technology Stack

- **Framework**: Agno (NVIDIA AI Agents)
- **Models**: OpenAI GPT-4o, GPT-4o-mini
- **Web Search**: Tavily
- **API**: FastAPI
- **Language**: Python 3.12+
- **Package Manager**: UV

## Project Structure

```
goalquest/
├── main.py                      # FastAPI application
├── models.py                    # Pydantic data models
├── agents/
│   ├── clarification_team.py    # Team 1: Goal clarification
│   └── planning_team.py         # Team 2: Plan generation
├── ARCHITECTURE.md              # Detailed architecture
├── README.md                    # Setup and usage
├── QUICKSTART.md               # 5-minute setup guide
├── IMPLEMENTATION_SUMMARY.md   # Technical details
├── FINAL_SUMMARY.md            # This file
└── test_api.py                 # API testing script
```

## Demo Flow

1. **User Input**: "I want to learn machine learning" + "3 months"
2. **Clarification**: System asks about experience, focus area, resources available
3. **SMART Objective**: "Build 5 AI-powered applications using Python and neural networks within 3 months"
4. **Roadmap Generation**: 
   - Milestone 1: Learn Python fundamentals (XP: 100, Due: Week 2)
   - Milestone 2: Master NumPy, Pandas, Matplotlib (XP: 150, Due: Week 4)
   - Milestone 3: Build first neural network (XP: 200, Due: Week 8)
   - Milestone 4: Complete ML project (XP: 250, Due: Week 12)
   - Total XP: 700
5. **Resources**: Tutorials, courses, articles for each milestone

## Why It Matters

### Impact Areas

1. **Education**: Help students create structured learning paths
2. **Career Development**: Guide professionals through skill development
3. **Community Projects**: Empower grassroots initiatives
4. **Personal Growth**: Make abstract ambitions concrete and achievable

### Differentiators

- **AI-Driven**: Not just templates - truly personalized guidance
- **Holistic**: Considers context, experience, constraints, motivation
- **Actionable**: Not just planning - actual roadmaps with resources
- **Gamified**: XP system keeps users engaged

## Running the Project

```bash
# 1. Install dependencies
uv sync

# 2. Setup environment
cp env_template.txt .env
# Add OPENAI_API_KEY and TAVILY_API_KEY

# 3. Start server
python main.py

# 4. Test (in another terminal)
python test_api.py
```

## API Usage Example

```bash
# 1. Submit goal
curl -X POST http://localhost:8000/api/goal/submit \
  -H "Content-Type: application/json" \
  -d '{"goal": "Learn Python", "timeframe": "2 months"}'

# 2. Get status
curl http://localhost:8000/api/goal/{goal_id}/status

# 3. Generate plan
curl -X POST http://localhost:8000/api/goal/{goal_id}/generate-plan

# 4. Get final plan
curl http://localhost:8000/api/goal/{goal_id}/plan
```

## Future Enhancements

- Frontend dashboard with visualization
- Progress tracking and milestone completion
- Calendar integration
- Social sharing and community features
- Mobile app
- Export to Notion, Calendar, etc.

## Conclusion

GoalQuest demonstrates the power of AI agent teams to create meaningful, practical solutions. By combining clarification, planning, and resource discovery into a coherent system, we help people turn dreams into reality.

**From dream to impact** - that's GoalQuest.

