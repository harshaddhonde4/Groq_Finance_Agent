# import necessary python libraries
from dotenv import load_dotenv
load_dotenv()  # loads GROQ_API_KEY from .env file

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.os import AgentOS

# create the AI finance agent using Groq (free tier - 14,400 req/day)
agent = Agent(
    name="Groq Finance Agent",
    model=Groq(id="llama-3.1-8b-instant"),
    tools=[DuckDuckGoTools(), YFinanceTools()],
    instructions=["Always use tables to display financial/numerical data. For text data use bullet points and small paragraphs."],
    debug_mode=True,
    markdown=True,
)

# UI for finance agent
agent_os = AgentOS(agents=[agent])
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="gemini_finance_agent:app", reload=True)
