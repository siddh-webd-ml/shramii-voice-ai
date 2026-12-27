
from datetime import datetime, timezone
from database.mongodb import get_database


def human_handoff_agent(state: dict) -> dict:
    if not state.get("human_escalation", False):
        return {}

    db = get_database()

    db.human_escalations.insert_one({
        "customer_id": state.get("customer_id"),
        "visit_id": state.get("visit_id"),
        "reason": state.get("decision_reason", "Manual review required"),
        "decision": state.get("decision"),
        "appliance_problem": state.get("appliance_problem"),
        "customer_reply": state.get("customer_reply"),
        "status": "pending",
        "created_at": datetime.now(timezone.utc)
    })

    return {
        "human_handoff_status": "pending"
    }
