
from agents.graph import agent_graph
from datetime import date

initial_state = {
    "customer_id": "C005",
    "visit_id": 5,
    "call_response": "1",

    "customer_reply": (
        "My washing machine is not draining water. "
        "My address is Vijay Nagar near C21 Mall. "
        "Please come between 9 and 11 AM."
    ),

    "appliance": "Washing Machine",
    "scheduled_date": date(2026, 12, 27),
    "preferred_slot": "09:00-11:00",
    "human_escalation": False
}

result = agent_graph.invoke({
    "customer_id": "C002",
    "visit_id": 2,
    "call_response": "1",
    "customer_reply": (
        "My refrigerator is not cooling properly. "
        "My address is Vijay Nagar near C21 Mall. "
        "Please come between 11 AM and 1 PM."
    ),
    "appliance": "Refrigerator",
    "scheduled_date": date(2026, 12, 27),
    "preferred_slot": "11:00-13:00",
    "human_escalation": False
})

print("\nFinal Agent Result:")
for key, value in result.items():
    print(f"{key}: {value}")
