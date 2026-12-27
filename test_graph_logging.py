
from datetime import date
from agents.graph import agent_graph

result = agent_graph.invoke({
    "customer_id": "C002",
    "visit_id": 2,
    "call_response": "1",
    "customer_reply": (
        "My refrigerator is not cooling. "
        "My address is Vijay Nagar near C21 Mall. "
        "Please come between 11 AM and 1 PM."
    ),
    "appliance": "Refrigerator",
    "scheduled_date": date(2026, 12, 27),
    "preferred_slot": "11:00-13:00",
    "human_escalation": False
})

print("Decision:", result.get("decision"))
print("Technician:", result.get("technician_name"))
print("Escalation:", result.get("human_escalation"))
