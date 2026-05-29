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

def analyst(state: AgentState) -> dict:
    query = state["query"]
    research = state["research"]
    feedback = state.get("feedback", "")

    research_text = "\n\n".join(research[-5:])

    prompt = f"""You are an expert analyst. Using the research provided, write a 
comprehensive, well-structured answer to the query.

Query: {query}

Research:
{research_text}

{f"Previous feedback to improve upon: {feedback}" if feedback else ""}

Write a thorough, accurate answer based strictly on the research provided."""

    response = llm.invoke(prompt)

    return {"answer": response.content}