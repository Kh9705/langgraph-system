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

def critic(state: AgentState) -> dict:
    query = state["query"]
    answer = state["answer"]

    prompt = f"""You are a strict quality critic. Evaluate this answer against the query.

Query: {query}
Answer: {answer}

Score the answer from 1-10 based on:
- Accuracy and factual correctness
- Completeness — does it fully address the query
- Clarity — is it well structured and easy to understand

Respond in exactly this format:
SCORE: <number>
FEEDBACK: <one paragraph explaining what is good and what needs improvement>"""

    response = llm.invoke(prompt)
    
    # parse score and feedback from response
    lines = response.content.strip().split("\n")
    score = int(lines[0].replace("SCORE:", "").strip())
    feedback = lines[1].replace("FEEDBACK:", "").strip()

    return {"score": score, "feedback": feedback}