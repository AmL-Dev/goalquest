# 🚀 GoalQuest - Quick Start Guide

Start both backend and frontend to run the full GoalQuest application.

## Prerequisites

- Python 3.12+ with UV or pip
- Node.js 18+
- API keys configured (see main README)

## Step-by-Step Setup

### 1. Start Backend (Terminal 1)

```bash
# Make sure you're in the project root
cd /path/to/goalquest

# Install Python dependencies
uv sync
# OR
pip install -e .

# Start the FastAPI server
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
✅ Connected to Supabase database
```

✅ **Backend running at**: http://localhost:8000

### 2. Start Frontend (Terminal 2)

```bash
# Navigate to frontend directory
cd goalquest

# Install Node dependencies (first time only)
npm install

# Start Next.js dev server
npm run dev
```

You should see:
```
✓ Ready in XXXms
○ Local: http://localhost:3000
```

✅ **Frontend running at**: http://localhost:3000

### 3. Open in Browser

Visit: **http://localhost:3000**

## Testing

### Quick Test
1. Enter a goal: "I want to learn Python"
2. Add timeframe: "3 months"
3. Click "Create My Goal Plan"
4. Wait 30-60 seconds for AI processing
5. Answer questions (if any)
6. View your SMART objective
7. Generate your action plan

### API Test
Run the automated tests:
```bash
python test_quick.py
```

## Architecture

```
┌─────────────────┐
│   Frontend      │
│   Next.js       │
│   :3000         │
└────────┬────────┘
         │ API calls
         ▼
┌─────────────────┐
│   Backend       │
│   FastAPI       │
│   :8000         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Supabase DB   │
│   PostgreSQL    │
└─────────────────┘
```

## Troubleshooting

### "Cannot connect to backend server"
- ✅ Check backend is running on port 8000
- ✅ Check `.env.local` has correct `BACKEND_URL`
- ✅ Try: `curl http://localhost:8000/` to test backend

### "Module not found"
- Backend: Run `uv sync` or `pip install -e .`
- Frontend: Run `npm install`

### Port conflicts
- Backend: Change port in `main.py` (line 310)
- Frontend: Next.js will auto-use next available port

### Database connection issues
- Check `.env` has `SUPABASE_PASSWORD` set
- Backend will continue without DB (with warning)

## Environment Files

### Backend `.env`
```env
OPENAI_API_KEY=your_key
TAVILY_API_KEY=your_key
SUPABASE_PASSWORD=your_password
```

### Frontend `.env.local`
```env
BACKEND_URL=http://localhost:8000
```

## Production Deployment

### Backend (FastAPI)
Deploy to:
- Vercel (as serverless functions)
- Railway
- Render
- Or any Python hosting

Update frontend `.env.local`:
```env
BACKEND_URL=https://your-backend.vercel.app
```

### Frontend (Next.js)
Deploy to:
- **Vercel** (recommended) - `vercel deploy`
- Netlify
- Any Node.js hosting

Set environment variable in hosting dashboard:
```
BACKEND_URL=https://your-backend-url.com
```

## What to Test

1. ✅ Submit a goal
2. ✅ Answer questionnaire (if presented)
3. ✅ View SMART objective
4. ✅ Generate action plan
5. ✅ Check backend logs for processing
6. ✅ Verify Supabase storage (conversation history)

## Next Steps

- Customize UI in `goalquest/app/components/`
- Add features in `app/api/`
- Modify prompts in `agents/*.py`
- Deploy both to production

## Commands Reference

```bash
# Backend
python main.py              # Start server
python test_quick.py       # Quick test
python test_api.py         # Full test suite

# Frontend
npm run dev                 # Dev server
npm run build              # Production build
npm run start              # Start production
```

🎉 **You're all set!** Start both servers and visit http://localhost:3000

