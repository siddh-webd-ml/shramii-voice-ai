
from agents.graph import agent_graph

initial_state = {
    "customer_id": "LS_SUCCESS_001",
    "visit_id": 9001,
    "customer_question": (
        "What is the washing machine inspection charge?"
    ),
    "human_escalation": False,
}

result = agent_graph.invoke(initial_state)

print("\nSuccessful LangGraph Run")
print("Decision:", result.get("decision"))
print("Answer:", result.get("rag_answer"))
print("Human escalation:", result.get("human_escalation"))
