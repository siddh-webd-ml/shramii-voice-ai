from agents.decision_agent import decision_agent

test_cases = [
    {
        "call_status": "confirmed",
        "decision": "collect_details",
        "appliance_problem": "Washing machine not draining",
        "human_escalation": False
    },
    {
        "call_status": "confirmed",
        "decision": "collect_details",
        "appliance_problem": "Burning smell coming from refrigerator",
        "human_escalation": False
    },
    {
        "call_status": "confirmed",
        "decision": "clarification_required",
        "human_escalation": True
    },
    {
        "call_status": "confirmed",
        "decision": "reschedule",
        "human_escalation": False
    },
    {
        "call_status": "cancelled",
        "decision": "review_cancellation",
        "human_escalation": False
    }
]

for index, state in enumerate(test_cases, start=1):
    result = decision_agent(state)

    print(f"\nTest Case {index}")
    print("Decision:", result["decision"])
    print("Reason:", result["decision_reason"])
    print("Human Escalation:", result["human_escalation"])