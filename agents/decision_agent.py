
from agents.scheduler import assign_technician
from agents.cancellation_agent import cancel_and_replace

def decision_agent(state: dict) -> dict:
    call_status = state.get("call_status", "")
    decision = state.get("decision", "")
    problem = state.get("appliance_problem", "").lower()
    customer_reply = state.get("customer_reply", "").lower()

    human_escalation = state.get("human_escalation", False)

    # Do not contact the customer again.
    if call_status == "do_not_call":
        return {
            "decision": "do_not_call",
            "decision_reason": "Customer requested no further calls.",
            "human_escalation": False,
            "next_agent": "end"
        }

    # Urgent safety-related issues.
    urgent_keywords = [
        "burning smell", "smoke", "sparking",
        "electric shock", "fire", "धुआं"
    ]

    if any(word in problem or word in customer_reply
           for word in urgent_keywords):
        return {
            "decision": "human_escalation",
            "decision_reason": "Urgent safety issue requires human attention.",
            "human_escalation": True,
            "next_agent": "end"
        }

    # Cancellation.
    if call_status == "cancelled":
        result = cancel_and_replace(state)

        return {
            **result,
            "next_agent": "end"
        }

    # Rescheduling.
    if decision == "reschedule":
        return {
            "decision": "reschedule",
            "decision_reason": "Customer needs a different appointment.",
            "human_escalation": False,
            "next_agent": "end"
        }

    # Unclear information.
    if human_escalation or decision == "clarification_required":
        return {
            "decision": "human_escalation",
            "decision_reason": state.get(
                "decision_reason",
                "Customer information needs clarification."
            ),
            "human_escalation": True,
            "next_agent": "end"
        }

    # Technician scheduling.
    visit_id = state.get("visit_id")
    appliance = state.get("appliance")
    scheduled_date = state.get("scheduled_date")
    preferred_slot = state.get("preferred_slot")

    if not all([visit_id, appliance, scheduled_date, preferred_slot]):
        return {
            "decision": "human_escalation",
            "decision_reason": "Required scheduling information is missing.",
            "human_escalation": True,
            "next_agent": "end"
        }

    result = assign_technician(
        visit_id=visit_id,
        appliance=appliance,
        scheduled_date=scheduled_date,
        preferred_slot=preferred_slot
    )

    if result["assigned"]:
        return {
            "decision": "schedule_visit",
            "decision_reason": result["reason"],
            "technician_id": result["technician_id"],
            "technician_name": result["technician_name"],
            "human_escalation": False,
            "next_agent": "end"
        }

    return {
        "decision": "human_escalation",
        "decision_reason": result["reason"],
        "human_escalation": True,
        "next_agent": "end"
    }
