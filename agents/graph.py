from agents.human_handoff import human_handoff_agent
from typing import Literal
from agents.persistence_agent import persist_call
from langgraph.graph import StateGraph, START, END
from agents.agent_logger import persist_details, persist_decision

from agents.state import AgentState
from agents.calling_agent import calling_agent
from agents.detail_agent import detail_agent
from agents.decision_agent import decision_agent
from agents.knowledge_agent import knowledge_agent


def route_entry(
    state: AgentState
) -> Literal["calling", "knowledge"]:

    if state.get("customer_question"):
        return "knowledge"

    return "calling"


def route_after_calling(
    state: AgentState
) -> Literal["detail", "decision", "end"]:

    next_agent = state.get("next_agent", "end")

    if next_agent == "detail":
        return "detail"

    if next_agent == "decision":
        return "decision"

    return "end"


def route_after_detail(
    state: AgentState
) -> Literal["decision"]:

    return "decision"
def route_after_persist_decision(
    state: AgentState
) -> Literal["human_handoff", "end"]:

    if state.get("human_escalation", False):
        return "human_handoff"

    return "end"

builder = StateGraph(AgentState)

# Register agents
builder.add_node("calling", calling_agent)
builder.add_node("detail", detail_agent)
builder.add_node("decision", decision_agent)
builder.add_node("knowledge", knowledge_agent)
builder.add_node("persist_call", persist_call)
builder.add_node("persist_details", persist_details)
builder.add_node("persist_decision", persist_decision)
builder.add_node("human_handoff", human_handoff_agent)



# Entry routing
builder.add_conditional_edges(
    START,
    route_entry,
    {
        "calling": "calling",
        "knowledge": "knowledge"
    }
)

# Calling workflow
builder.add_edge("calling", "persist_call")

builder.add_conditional_edges(
    "persist_call",
    route_after_calling,
    {
        "detail": "detail",
        "decision": "decision",
        "end": END
    }
)

# Detail workflow

builder.add_edge("detail", "persist_details")
builder.add_edge("persist_details", "decision")

# Knowledge workflow
builder.add_edge("knowledge", "persist_decision")

# Decision workflow
builder.add_edge("decision", "persist_decision")
builder.add_conditional_edges(
    "persist_decision",
    route_after_persist_decision,
    {
        "human_handoff": "human_handoff",
        "end": END
    }
)

builder.add_edge("human_handoff", END)
agent_graph = builder.compile()
