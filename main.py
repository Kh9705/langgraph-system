from src.graph import app

result = app.invoke({
    "query": "Tell me about Fifa World Cup 2026 and favourite teams to win competition?",
    "plan": [],
    "research": [],
    "answer": "",
    "score": 0,
    "feedback": "",
    "iterations": 0
})

print("=== PLAN ===")
for i, step in enumerate(result["plan"], 1):
    print(f"{i}. {step}")

print("\n=== RESEARCH SNIPPETS ===")
for i, r in enumerate(result["research"][:3], 1):  # first 3 only
    print(f"\n--- Result {i} ---")
    print(r[:300])  # first 300 chars only, else too long

print("\n=== FINAL ANSWER ===")
print(result["answer"])

print(f"\nScore: {result['score']}/10")
print(f"Feedback: {result['feedback']}")
print(f"Iterations: {result['iterations']}")