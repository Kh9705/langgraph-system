from typing import TypedDict,Annotated

import operator

class AgentState(TypedDict):

    query: str
    plan: list[str]
    research: Annotated[list[str],operator.add]
    answer:str
    score:int
    feedback:str
    iterations:int 


