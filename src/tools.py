import os
from dotenv import load_dotenv
from langchain_tavily import TavilySearch

load_dotenv()

tavily_tool = TavilySearch(
    max_results=5,
    search_depth="advanced",
)