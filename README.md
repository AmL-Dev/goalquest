# GoalQuest — from dream to impact 🎯

> GoalQuest helps you structure your vague ambitions into a personalized actionable plan, with practical resources for each step of your journey.

It’s built using multi-agent orchestration, context-aware reasoning and autonomous tool integration, leveraging NVIDIA Nemotron capabilities.

- **Backend**: FastAPI + Agno (NVIDIA AI Agents)
- **Frontend**: Next.js 14 (TypeScript, App Router, Tailwind)
- **AI Models**: NVIDIA Nemotron (nemotron-nano-9b-v2)
- **Search**: Tavily (resource discovery)
- **Persistence**: Optional Supabase PostgreSQL for conversation history
- **Package Manager**: UV (recommended) or pip

---

## Contents

- Overview
- Architecture (+ diagram)
- Project structure
- Setup (backend + frontend)
- Environment variables
- Running (dev)
- API endpoints
- Frontend overview
- Supabase integration
- Testing
- Troubleshooting
- Deployment
- Roadmap
- License & acknowledgments

---

## Overview

GoalQuest turns “I want to learn AI” into a concrete plan. It:
- Clarifies the goal with targeted questions when needed
- Produces a SMART objective
- Builds a realistic roadmap with milestones, resources, due dates, and XP

Typical user flow:
1) Submit goal (+ optional timeframe)
2) Answer clarifying questions (if needed)
3) Review SMART objective
4) Generate action plan

## App screenshot

![App screenshot](readme_pictures/appscreenshot.png)

---

## Architecture

Two specialized AI agent teams coordinate to deliver end-to-end planning:

- Team 1: Goal Clarification
  - Goal Analyzer: identifies gaps
  - Questionnaire Generator: asks focused questions
  - SMART Formulator: outputs SMART objective

- Team 2: Plan Generation
  - Goal Decomposer: milestones
  - Resource Finder: Tavily-backed search
  - Timeline Planner: realistic schedule + XP
  - Deliverable Formulator: measurable outputs

![Architecture](architecturediagram.png)

---

## Project structure

```
.
├── agents/                         # Agent team definitions and tools
│   ├── clarification_team.py       # Goal clarification team
│   └── planning_team.py            # Plan generation team
├── goalquest/                      # Next.js 14 frontend app
│   ├── app/
│   │   ├── api/                    # Next.js API routes (proxy to backend)
│   │   ├── components/             # UI components
│   │   ├── lib/                    # Types and API client
│   │   ├── page.tsx                # Home page
│   │   └── layout.tsx              # Root layout
│   └── package.json
├── database.py                     # Supabase connection (optional)
├── main.py                         # FastAPI app (5 endpoints)
├── models.py                       # Pydantic data models
├── pyproject.toml                  # Python dependencies & config
├── test_api.py                     # Full integration tests
├── test_quick.py                   # Quick smoke tests
├── env_template.txt                # Backend env template
└── README.md                       # This file
```

---

## Setup

### Prerequisites
- Python 3.12+
- Node.js 18+
- UV (recommended) or pip

### Backend (Terminal 1)
```
# From repo root
uv sync
# or
pip install -e .

# Create .env
cp env_template.txt .env
# Add your keys (see Environment variables)

# Start API
python main.py
```
- API: http://localhost:8000

### Frontend (Terminal 2)
```
cd goalquest
npm install

# If needed, set frontend env
# echo "BACKEND_URL=http://localhost:8000" > .env.local

npm run dev
```
- App: http://localhost:3000

---

## Environment variables

Backend `.env` (copy from `env_template.txt`):
```
OPENAI_API_KEY=your_key
TAVILY_API_KEY=your_key
# Supabase (optional for conversation persistence)
SUPABASE_PROJECT=your_project_id
SUPABASE_PASSWORD=your_password
```

Frontend `.env.local` (optional if proxying to local backend):
```
BACKEND_URL=http://localhost:8000
```

---

## Running

- Start backend: `python main.py`
- Start frontend: `npm run dev` in `goalquest/`

Then open http://localhost:3000

---

## API endpoints

- POST `/api/goal/submit` – Submit initial goal
- POST `/api/goal/{goal_id}/questionnaire-response` – Submit answers
- GET `/api/goal/{goal_id}/status` – Get current status
- POST `/api/goal/{goal_id}/generate-plan` – Generate roadmap
- GET `/api/goal/{goal_id}/plan` – Fetch full plan

Example submit:
```
curl -X POST http://localhost:8000/api/goal/submit \
  -H "Content-Type: application/json" \
  -d '{"goal": "Learn Python", "timeframe": "2 months"}'
```

---

## Frontend overview (Next.js 14)

- Component flow: `GoalInput` → `QuestionnaireForm` → `SMARTObjective` → Plan
- API layer:
  - Client: `goalquest/app/lib/api.ts`
  - Server proxy routes: `goalquest/app/api/goal/*`
- UI: Tailwind CSS, accessible components, loading and error states

Typical dev loop:
- Update API calls in `lib/api.ts`
- Adjust UI in `app/components/*`
- Add/modify routes in `app/api/*/route.ts`

---

## Supabase integration (optional)

- Purpose: persist conversation history per goal (session-based), enabling context across calls
- Configuration: `database.py` builds a Postgres connection from `.env`
- Session ID format: `goal_{goal_id}`; both teams read/write history for the same session
- Graceful fallback: if DB isn’t configured, backend runs with in-memory data only

Required env for DB:
```
SUPABASE_PROJECT=edhmngufwmcknpoxreja
SUPABASE_PASSWORD=your_password_here
```
Connection string (constructed):
```
postgresql://postgres:{SUPABASE_PASSWORD}@db.{SUPABASE_PROJECT}:5432/postgres
```

---

## Testing

Quick smoke tests:
```
# Terminal 1
python main.py

# Terminal 2
python test_quick.py
```

Full integration tests:
```
python test_api.py
```

Covers: health, submit, status, questionnaire, generate-plan, get plan, errors, list goals.

---

## Troubleshooting

- Cannot connect to backend
  - Ensure `python main.py` is running on :8000
  - Set `BACKEND_URL` in `goalquest/.env.local`
  - `curl http://localhost:8000/` should return a health message

- Module not found (backend)
  - Run `uv sync` or `pip install -e .`

- Type/CORS errors (frontend)
  - Run `npm install`; ensure backend is up; check proxy routes under `app/api`

- Slow plan generation
  - Plan creation can take 30–120s depending on model latency

---

## Deployment

Backend (FastAPI):
- Any Python host (Railway, Render, etc.)
- Provide `.env` with required keys

Frontend (Next.js):
- Vercel (recommended)
- Set `BACKEND_URL` to your deployed backend URL

---

## Roadmap

- Frontend dashboard and timeline visualization
- Progress tracking and milestone validation
- Calendar/Notion export
- Auth and multi-user workspaces

---

## License

MIT

## Acknowledgments

Built for the NVIDIA Agents for Impact Hackathon using the Agno framework, NVIDIA Nemotron models, and Tavily search.

