import os
from dotenv import load_dotenv
from langchain.tools import tool
from langchain_community.tools import TavilySearchResults

load_dotenv()
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
@tool
def search_web(query: str = "") -> str:
    """Busca informações na web baseada na consulta fornecida."""
    tavily_search = TavilySearchResults(max_results=3, api_key=TAVILY_API_KEY)
    search_docs = tavily_search.invoke(query)
    return search_docs