from agents.detail_agent import detail_agent

test_cases = [
    "Actually, I will not be home tomorrow.",
    "Come sometime after lunch, maybe."
]

for reply in test_cases:

    print("\nCustomer reply:", reply)

    result = detail_agent({
        "customer_reply": reply
    })

    print("Decision:", result["decision"])
    print("Preferred slot:", result["preferred_slot"])
    print("Human escalation:", result["human_escalation"])