import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from src.state import AgentState
from src.tools import tavily_tool

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

def researcher(state: AgentState) -> dict:
    result = []
    plan = state["plan"]
    feedback = state.get("feedback", "")

    for x in plan:
        query = f"{x} {feedback}" if feedback else x
        search_results = tavily_tool.invoke(query)

        for r in search_results["results"]:
            result.append(f"Source: {r['url']}\n{r['content']}")

    return {
        "research": result,
        "iterations": state["iterations"] + 1
    }