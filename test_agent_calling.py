from agents.calling_agent import calling_agent

test_responses = [
    "1",
    "2",
    "3",
    "7",
    "",
    "do not call",
    "Do not call me again"
]

for response in test_responses:

    state = {
        "customer_id": "C001",
        "call_response": response
    }

    result = calling_agent(state)

    print("\nInput:", repr(response))
    print("Status:", result["call_status"])
    print("Next Agent:", result["next_agent"])