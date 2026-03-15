from langgraph.constants import END
from langgraph.graph import StateGraph
from typing_extensions import TypedDict

from agents import news_agent, router_agent, scam_agent
from guardrails import input_guardrail_node


class AgenState(TypedDict):
    input:str
    route:str
    response:str
    blocked:str
    reason:str

def input_decision(state):
    if state.get("blocked"):
        return "end"
    return "router"


graph = StateGraph(AgenState)

graph.add_node("input_guard" , input_guardrail_node)
graph.add_node("router", router_agent)
graph.add_node("news_agent", news_agent)
graph.add_node("scam_agent", scam_agent)


graph.set_entry_point("input_guard")

graph.add_conditional_edges("input_guard",input_decision,{"router" : "router", "end" : END})


def router_decision(state):

    if state["route"] == "news" :
        return  "news"
    elif state["route"] == "scam" :
        return "scam"
    else:
        return "news"

graph.add_conditional_edges("router", router_decision,
                            {"news": "news_agent",
                                    "scam" : "scam_agent"})

graph.add_edge("news_agent", END)
graph.add_edge("scam_agent", END)


compiled_graph = graph.compile()