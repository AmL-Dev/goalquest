# Testing Guide for GoalQuest API

## Overview

This document describes the testing strategy and tools for GoalQuest API.

## Test Files

### 1. `test_quick.py` - Quick Smoke Tests
**Purpose**: Fast validation that the API is working

**What it tests**:
- ✅ Server health check
- ✅ Goal submission
- ✅ Status retrieval
- ✅ List all goals

**Usage**:
```bash
# Terminal 1: Start server
python main.py

# Terminal 2: Run quick tests
python test_quick.py
```

**Best for**: Development, quick validation, debugging

### 2. `test_api.py` - Comprehensive Test Suite
**Purpose**: Full API testing with all scenarios

**What it tests**:
- ✅ Health check endpoint
- ✅ Goal submission with validation
- ✅ Status retrieval
- ✅ Questionnaire submission
- ✅ Plan generation
- ✅ Complete workflow (end-to-end)
- ✅ Plan retrieval
- ✅ Error handling (404, invalid inputs)
- ✅ List all goals

**Usage**:
```bash
# Terminal 1: Start server
python main.py

# Terminal 2: Run comprehensive tests
python test_api.py
```

**Best for**: Integration testing, pre-deployment validation, CI/CD

## Test Workflow

### Quick Test Workflow
```
1. Health check ✓
2. Submit goal ✓
3. Get status ✓
4. List goals ✓
```

### Complete Test Workflow
```
1. Health check ✓
2. Submit goal ✓
3. Get initial status ✓
4. Submit questionnaire ✓
5. Generate plan ✓
6. Get complete plan ✓
7. Error handling tests ✓
8. List all goals ✓
```

## Running Tests

### Prerequisites
1. Server must be running (`python main.py`)
2. Database configured (Supabase credentials in `.env`)
3. API keys configured (OpenAI, Tavily)

### Quick Start
```bash
# Terminal 1: Start the API
python main.py

# Terminal 2: Run tests
python test_quick.py     # Quick validation
python test_api.py       # Full test suite
```

## Test Scenarios

### 1. Submit Goal Test
**Endpoint**: `POST /api/goal/submit`

**Test Data**:
```json
{
  "goal": "Learn Python programming",
  "timeframe": "3 months"
}
```

**Expected Response**:
```json
{
  "goal_id": "uuid",
  "status": "pending_clarification",
  "needs_questionnaire": true/false,
  "questionnaire": [...],
  "smart_objective": "..."
}
```

### 2. Get Status Test
**Endpoint**: `GET /api/goal/{goal_id}/status`

**Expected Response**:
```json
{
  "status": "pending_clarification|objective_ready|planning|plan_ready",
  "smart_objective": "...",
  "plan": {...}
}
```

### 3. Questionnaire Response Test
**Endpoint**: `POST /api/goal/{goal_id}/questionnaire-response`

**Test Data**:
```json
{
  "answers": {
    "experience": "Beginner",
    "focus": "Data science",
    "time_commitment": "10 hours/week"
  }
}
```

**Expected Response**:
```json
{
  "status": "objective_ready",
  "smart_objective": "..."
}
```

### 4. Generate Plan Test
**Endpoint**: `POST /api/goal/{goal_id}/generate-plan`

**Note**: This can take 30-60 seconds to complete

**Expected Response**:
```json
{
  "status": "plan_ready",
  "plan": {
    "smart_objective": "...",
    "milestones": [...],
    "total_xp": 500,
    "estimated_completion": "2024-04-01"
  }
}
```

### 5. Get Plan Test
**Endpoint**: `GET /api/goal/{goal_id}/plan`

**Expected Response**:
```json
{
  "smart_objective": "...",
  "milestones": [
    {
      "id": "m1",
      "title": "...",
      "description": "...",
      "resources": [...],
      "deliverable": "...",
      "due_date": "...",
      "xp": 100
    }
  ],
  "total_xp": 500,
  "estimated_completion": "2024-04-01"
}
```

### 6. Error Handling Tests
- ✅ Invalid goal_id returns 404
- ✅ Missing required fields handled gracefully
- ✅ Server unavailable detection
- ✅ Timeout handling

### 7. List Goals Test
**Endpoint**: `GET /api/goals`

**Expected Response**:
```json
{
  "goals": [
    {
      "id": "uuid",
      "original_goal": "...",
      "status": "...",
      "created_at": "..."
    }
  ]
}
```

## Test Output

### Success Output
```
✅ PASS: Server is healthy: {'message': 'GoalQuest API', 'status': 'healthy'}
✅ PASS: Goal created successfully: abc-123-def
✅ PASS: Status retrieved: objective_ready
```

### Failure Output
```
❌ FAIL: Could not connect to server
❌ FAIL: Unexpected status code: 404
❌ FAIL: Response missing required fields
```

## Debugging Failed Tests

### Connection Errors
**Problem**: `Could not connect to API`

**Solutions**:
1. Ensure server is running: `python main.py`
2. Check server is on port 8000
3. Verify no firewall blocking

### Timeout Errors
**Problem**: Tests timing out

**Solutions**:
1. Increase timeout values in test files
2. Check database connection
3. Verify API keys are set

### 500 Errors
**Problem**: Server errors

**Solutions**:
1. Check `.env` file has all required keys
2. Verify Supabase connection
3. Check OpenAI API key is valid
4. Review server logs

### 404 Errors
**Problem**: Endpoint not found

**Solutions**:
1. Verify endpoint URL is correct
2. Check FastAPI routes are registered
3. Ensure goal_id exists

## Test Coverage

### API Endpoints
| Endpoint | Method | Coverage |
|----------|--------|----------|
| `/` | GET | ✅ Quick test |
| `/api/goal/submit` | POST | ✅ Full test |
| `/api/goal/{id}/status` | GET | ✅ Full test |
| `/api/goal/{id}/questionnaire-response` | POST | ✅ Full test |
| `/api/goal/{id}/generate-plan` | POST | ✅ Full test |
| `/api/goal/{id}/plan` | GET | ✅ Full test |
| `/api/goals` | GET | ✅ Full test |

### Test Types
| Type | Coverage |
|------|----------|
| Happy path | ✅ All endpoints |
| Error handling | ✅ 404, timeouts, invalid data |
| Workflow | ✅ Complete user journey |
| Performance | ⚠️ Basic timeout checks |
| Load testing | ❌ Not included |

## Continuous Integration

### Recommended CI Setup

```yaml
name: Test GoalQuest API

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.12'
      - name: Install dependencies
        run: |
          pip install uv
          uv sync
      - name: Start server
        run: python main.py &
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          TAVILY_API_KEY: ${{ secrets.TAVILY_API_KEY }}
          SUPABASE_PASSWORD: ${{ secrets.SUPABASE_PASSWORD }}
      - name: Run tests
        run: python test_api.py
```

## Manual Testing Checklist

Before deploying, manually verify:

- [ ] Health check returns 200
- [ ] Can submit a goal
- [ ] Can retrieve goal status
- [ ] Questionnaire flow works
- [ ] Plan generation completes
- [ ] Can retrieve complete plan
- [ ] Error handling works (404, etc.)
- [ ] Database persists conversations
- [ ] Session isolation works (multiple goals)
- [ ] API responses are well-formed JSON

## Performance Benchmarks

Expected response times:

| Endpoint | Expected Time |
|----------|---------------|
| Health check | < 100ms |
| Submit goal | 2-5s |
| Get status | < 500ms |
| Questionnaire | 3-8s |
| Generate plan | 30-120s |
| Get plan | < 500ms |

## Troubleshooting

### Tests Fail with "Connection Refused"
- Start the server: `python main.py`
- Check port 8000 is free

### Tests Time Out
- Increase timeout values
- Check database connection
- Verify API keys are valid

### Tests Return 500 Errors
- Check server logs
- Verify `.env` file is complete
- Test database connection manually

## Best Practices

1. **Run quick tests during development** for fast feedback
2. **Run full tests before committing** to catch issues early
3. **Check server logs** if tests fail
4. **Keep test data clean** - tests may create goals in database
5. **Use descriptive test names** for better error messages

## Summary

- **`test_quick.py`**: Fast smoke tests for development
- **`test_api.py`**: Comprehensive integration tests
- Both require server running first
- Tests validate all endpoints and error cases
- Output provides clear pass/fail indicators

