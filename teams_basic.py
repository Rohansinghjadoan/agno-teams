from agno.agent import Agent
from agno.team import Team
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv

load_dotenv()

llm=Gemini(id="gemini-2.5-flash")
#news search agent
news_agent=Agent(
    id='news_agent',
    name='News Agent',
    model=llm,
    role='Get the latest news headlnes and give summary',
    instructions=["You are a news search agent'",
                "search for the latest news headlines using DuckDuckGo and provide a brief summary of each article."],
    tools=[DuckDuckGoTools()]
)

#web search agent
web_search_agent=Agent(
    id='web_search_agent',
    name='Web seach agent',
    model=llm,
    role="Get information for places to visit at the destination",
    instructions=["You are a web search agent",
                  "your goal is to search for places of interest for a particular destination"],
    tools=[DuckDuckGoTools()]

)

#form a team 
travel_agent=Team(
    members=[news_agent,web_search_agent],
    model=llm,
    name="Travel Agent Team",
    id="travel_agent_team",
    role="You are a team leader and you delegate tasks to members",
    instructions=["You are an expert travel agent",
                  "you team members can get latest news and places of interest for a particular destination",
                  "your task is to present the output using proper headlines"],
    stream=True,
    debug_mode=True,
    markdown=True

)

travel_agent.cli_app(stream=True,markdown=True)


