# Supabase Database Integration

## Overview

GoalQuest now uses **Supabase PostgreSQL database** to maintain conversation history for each goal throughout the entire generation process.

## Key Features

✅ **Session-Based Persistence**: Each goal gets a unique session ID that maintains conversation history  
✅ **Context Preservation**: Agents remember previous interactions within the same goal session  
✅ **Multi-Step Conversations**: History is preserved across all API calls for the same goal  
✅ **Database-Driven**: Uses PostgreSQL via Supabase for reliable storage  

## Architecture Changes

### 1. Database Configuration (`database.py`)
- New module for Supabase connection
- Gets credentials from environment variables
- Provides global database instance
- Handles connection errors gracefully

### 2. Agent Team Updates
Both `clarification_team.py` and `planning_team.py` now accept:
- `session_id`: Unique session ID per goal
- `db`: Database instance for storage
- `add_history_to_context=True`: Include history in context
- `read_chat_history=True`: Read previous messages

### 3. Main Application Updates (`main.py`)
- Database connection on startup
- Unique session ID per goal: `goal_{goal_id}`
- Teams created dynamically with session and db
- Graceful fallback if database unavailable

## Session Management

### How It Works

1. **User submits goal** (`POST /api/goal/submit`)
   - Unique goal_id generated
   - Session ID: `goal_{goal_id}`
   - Database stores first interaction

2. **User answers questionnaire** (`POST /api/goal/{id}/questionnaire-response`)
   - Uses SAME session_id (`goal_{goal_id}`)
   - Database retrieves previous context
   - Agent has full conversation history

3. **User generates plan** (`POST /api/goal/{id}/generate-plan`)
   - Uses SAME session_id (`goal_{goal_id}`)
   - Planning team has access to:
     - Original goal
     - Questionnaire Q&A
     - SMART objective creation
   - Creates contextually aware roadmap

### Session Flow

```
Goal Creation → Session: goal_abc123
    ↓
Clarification → Session: goal_abc123 (reads history)
    ↓
Questionnaire → Session: goal_abc123 (reads history)
    ↓
SMART Objective → Session: goal_abc123 (reads history)
    ↓
Plan Generation → Session: goal_abc123 (reads history)
```

**Result**: All interactions for one goal share the same session and maintain full context!

## Environment Configuration

### Required Variables

Add to your `.env` file:

```env
# Supabase Configuration
SUPABASE_PROJECT=edhmngufwmcknpoxreja
SUPABASE_PASSWORD=your_password_here
```

### Connection String

The connection string is automatically constructed:

```python
postgresql://postgres:{SUPABASE_PASSWORD}@db.{SUPABASE_PROJECT}:5432/postgres
```

## Code Example

### Before (No Database)
```python
# Agents had no memory between calls
team = create_clarification_team()
response = team.run("Analyze this goal...")
```

### After (With Database)
```python
# Each goal gets its own session
session_id = f"goal_{goal_id}"
db = get_db_instance()

# Team remembers all previous conversations
team = create_clarification_team(session_id=session_id, db=db)
response = team.run("Analyze this goal...")

# Later, same session maintains history
team2 = create_clarification_team(session_id=session_id, db=db)
response2 = team2.run("Create SMART objective...")  # Has context from previous calls!
```

## Benefits

1. **Contextual Conversations**: Agents understand the full conversation history
2. **Continuity**: Each goal maintains its own isolated session
3. **Scalability**: PostgreSQL handles concurrent goals efficiently
4. **Reliability**: Production-ready database infrastructure
5. **Debugging**: Can inspect conversation history in database

## Data Storage

### What's Stored in Database

- **Session Data**: Conversation history per session ID
- **Message History**: All agent interactions
- **Context**: Maintained across multiple API calls
- **Agent States**: For debugging and auditing

### What's Not Stored (Remains In-Memory)

- Goal metadata (original goal, timeframe, status)
- SMART objectives
- Plans and milestones
- This remains in `goals_db` dict for simplicity

## Migration Notes

### For Development
The system gracefully handles missing database:
- If database unavailable, continues without persistence
- Logs warning message
- Conversation history won't persist (but functionality remains)

### For Production
Ensure Supabase credentials are properly configured:
1. Set `SUPABASE_PROJECT` in `.env`
2. Set `SUPABASE_PASSWORD` in `.env`
3. Verify database connection on startup

## Testing

### Check Database Connection

Start the server and look for:
```
✅ Connected to Supabase database
```

If you see a warning instead:
```
⚠️  Warning: Could not connect to database: ...
```

Check your `.env` file and Supabase credentials.

### Test Session Persistence

1. Create a goal: `POST /api/goal/submit`
2. Submit questionnaire (if needed): `POST /api/goal/{id}/questionnaire-response`
3. Generate plan: `POST /api/goal/{id}/generate-plan`

Each call uses the same `session_id`, so agents maintain context!

## Troubleshooting

### Error: "Missing Supabase configuration"
**Solution**: Set `SUPABASE_PROJECT` and `SUPABASE_PASSWORD` in `.env`

### Error: Connection refused
**Solution**: 
- Check Supabase project is active
- Verify connection string format
- Check firewall/network settings

### Warning: Database unavailable
**Solution**: 
- System continues with in-memory storage
- Check connection string and credentials
- Review Supabase project status

## Future Enhancements

Possible improvements:
- Move goal metadata to database (not just conversation history)
- Add database migrations
- Add conversation history endpoints
- Implement goal persistence across restarts
- Add analytics on conversation patterns

## Summary

The Supabase integration provides:
- ✅ Persistent conversation history per goal
- ✅ Context-aware agent responses
- ✅ Production-ready database storage
- ✅ Isolated sessions per goal
- ✅ Graceful error handling

Your GoalQuest now maintains full conversation context throughout the entire goal generation process! 🎯

