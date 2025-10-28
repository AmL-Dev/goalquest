import os
from fastapi import FastAPI
from pydantic import BaseModel
from agno.agent import Agent
from agno.models.google import Gemini
from agno.storage.sqlite import SqliteStorage
from agno.memory.v2.db.sqlite import SqliteMemoryDb
from agno.memory.v2.memory import Memory
from dotenv import load_dotenv

BASEDIR = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(BASEDIR, ".env"))

router = FastAPI()

class Body(BaseModel):
    message: str

storage = SqliteStorage(table_name="agent_sessions", db_file="tmp/agents.db")
memory = Memory(
    db=SqliteMemoryDb(table_name="memory", db_file="tmp/memory.db"),
    model=Gemini(
        id=os.environ['DEFAULT_MODEL'],
        vertexai=os.environ['GOOGLE_GENAI_USE_VERTEXAI'],
        project_id=os.environ['GOOGLE_CLOUD_PROJECT'],
        location=os.environ['GOOGLE_CLOUD_LOCATION'],
    )
)

agent = Agent(
    session_id="s_1234",
    user_id="u_123",
    model=Gemini(
        id=os.environ['DEFAULT_MODEL'],
        vertexai=os.environ['GOOGLE_GENAI_USE_VERTEXAI'],
        project_id=os.environ['GOOGLE_CLOUD_PROJECT'],
        location=os.environ['GOOGLE_CLOUD_LOCATION'],
    ),
    add_history_to_messages=True,
    storage=storage,
    memory=memory,
    enable_agentic_memory=True,
)

@router.post("/run")
async def run(body: Body):
    response = agent.run(body.message)
    return {"response": response.content}
