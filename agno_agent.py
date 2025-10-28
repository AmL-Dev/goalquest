from agno.agent import Agent
from agno.models.nvidia import Nvidia
from agno.tools.tavily import TavilyTools

from dotenv import load_dotenv
import os

BASEDIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASEDIR, ".env"))


agent = Agent(
  tools=[TavilyTools()],
  model=Nvidia(id="nvidia/nvidia-nemotron-nano-9b-v2"),
  markdown=True,
)
agent.print_response("Search tavily for latest news about language models", markdown=True)