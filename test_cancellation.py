
from agents.graph import agent_graph
from datetime import date

initial_state = {
    "customer_id": "C004",
    "visit_id": 4,
    "call_response": "2",
    "appliance": "Microwave",
    "scheduled_date": date(2026, 12, 27),
    "preferred_slot": "13:00-15:00"
}

result = agent_graph.invoke(initial_state)

print("\nCancellation Result:")
for key, value in result.items():
    print(f"{key}: {value}")
