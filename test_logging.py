
from agents.agent_logger import persist_details, persist_decision

test_state = {
    "customer_id": "TEST001",
    "visit_id": None,
    "appliance_problem": "Refrigerator is not cooling",
    "address_landmark": "Vijay Nagar, Indore",
    "preferred_slot": "11:00-13:00",
    "language": "English",
    "human_escalation": False,
    "decision": "schedule_visit",
    "decision_reason": "Test logging only",
    "technician_id": "T001",
    "rag_answer": None
}

persist_details(test_state)
persist_decision(test_state)

print("Details and decision logging completed!")
