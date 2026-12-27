from agents.graph import agent_graph

initial_state = {
    "customer_id": "LS_ESCALATION_001",
    "visit_id": 9002,
    "customer_question": (
        "How much does it cost to replace "
        "my washing machine motor?"
    ),
    "human_escalation": False,
}

result = agent_graph.invoke(initial_state)

print("\nLangGraph Escalation Run")
print("Decision:", result.get("decision"))
print("Answer:", result.get("rag_answer"))
print("Human escalation:", result.get("human_escalation"))
print("Handoff status:", result.get("human_handoff_status"))