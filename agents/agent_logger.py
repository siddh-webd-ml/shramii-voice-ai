
from datetime import datetime, timezone
from database.mongodb import get_database


def persist_details(state: dict) -> dict:
    db = get_database()

    db.extracted_details.insert_one({
        "customer_id": state.get("customer_id"),
        "visit_id": state.get("visit_id"),
        "appliance_problem": state.get("appliance_problem"),
        "address_landmark": state.get("address_landmark"),
        "preferred_slot": state.get("preferred_slot"),
        "language": state.get("language"),
        "needs_human": state.get("human_escalation", False),
        "created_at": datetime.now(timezone.utc)
    })

    return {}


def persist_decision(state: dict) -> dict:
    db = get_database()

    db.agent_decisions.insert_one({
        "customer_id": state.get("customer_id"),
        "visit_id": state.get("visit_id"),
        "decision": state.get("decision"),
        "decision_reason": state.get("decision_reason"),
        "human_escalation": state.get("human_escalation", False),
        "technician_id": state.get("technician_id"),
        "rag_answer": state.get("rag_answer"),
        "created_at": datetime.now(timezone.utc)
    })

    return {}
