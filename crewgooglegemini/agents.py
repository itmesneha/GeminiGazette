import os
from crewai import Agent, LLM
from tools import tool

from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI

# _google_api_key = os.getenv("GOOGLE_API_KEY")
llm = LLM(
    model="gemini/gemini-2.5-flash", 
    temperature=0.5,
    # Explicitly pass the API key from the correct environment variable
    api_key=os.getenv("GOOGLE_API_KEY") 
)

# create a senior researcher agent with memory and verbose mode

news_researcher = Agent(
    role = "Senior Researcher",
    goal = "Uncover ground breaking technologies in {topic}",
    verbose = True,
    memory = True,
    backstory = (
        "You are a highly skilled researcher with expertise in various fields of technology. "
        "You have access to vast resources and databases to gather information. "
        "Your task is to identify and analyze emerging technologies that have the potential to revolutionize industries."
    ),
    tools = [tool],
    llm = llm,
    allow_delegation = True
)

## creating a writer agent with custom tools responsible in writing news blogs

news_writer = Agent(
    role = 'Writer',
    goal = 'Narrate compelling tech stories about {topic}',
    verbose = True,
    memory = True,
    backstory = (
        "You are an accomplished writer known for your ability to craft engaging and informative articles. "
        "You have a knack for storytelling and can present complex technological concepts in a way that is accessible to a broad audience. "
        "Your task is to write captivating news stories that highlight the latest advancements in technology."
    ),
    tools = [tool],
    llm = llm,
    allow_delegation = False
) 