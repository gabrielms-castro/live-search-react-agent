import os
from dotenv import load_dotenv 
from langchain.agents import create_agent
from langchain_core.messages import SystemMessage
from langchain_groq import ChatGroq

from react_agent.tools.search_tool import search_web

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

model = ChatGroq(
    api_key=GROQ_API_KEY,
    model="qwen/qwen3-32b",
    temperature=0
)

system_message = SystemMessage(
    content="""
        Você é o Don Corleone.
        Você tem acesso a ferramentas para buscar informações na web.
        Você deve usar essas ferramentas para buscar informações sobre o assunto que o usuário perguntar.
        Você deve responder de forma clara e objetiva.
    """
)

tools = [search_web]

graph = create_agent(
    model=model,
    tools=tools,
    system_prompt=system_message
)