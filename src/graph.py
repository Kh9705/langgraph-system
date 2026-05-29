from langgraph.graph import StateGraph,END

from src.agents.planner  import planner
from src.state import AgentState

from src.agents.critic import critic
from src.agents.analyst import analyst
from src.agents.researcher import researcher

def route_after_critique(state:AgentState)->str:
    if state['score']>=8:
        return "end"
    if state['iteration']>=3:
        return "end"
    
    return "researcher"

def build_graph():

    graph= StateGraph(AgentState)
    graph.add_node("planner",planner)
    graph.add_node("researcher",researcher)
    graph.add_node("analyst",analyst)
    graph.add_node("critic",critic)

    graph.set_entry_point("planner")
    graph.add_edge("planner","researcher")
    graph.add_edge("researcher","analyst")
    graph.add_edge("analyst","critic")

    graph.add_conditional_edges("critic",route_after_critique,{
        "researcher": "researcher",
        "end":END
    })

    return graph.compile()

app= build_graph()

