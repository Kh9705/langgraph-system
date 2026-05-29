import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from src.state import AgentState

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

def planner(state: AgentState) -> dict:
    query = state["query"]

    prompt = f"""You are a research planner. Your job is to break down a complex query 
into 3-4 focused sub-questions that when answered together will fully address the main query.

Main query: {query}

Return ONLY a Python list of strings, nothing else. Example format:
["sub-question 1", "sub-question 2", "sub-question 3"]"""

    response = llm.invoke(prompt)
    
    import ast
    plan = ast.literal_eval(response.content.strip())
    
    return {"plan": plan, "iterations": 0}