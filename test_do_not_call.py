from agents.persistence_agent import persist_call

state = {
    "customer_id": "C010",
    "visit_id": None,
    "call_response": "Do not call me again",
    "call_status": "do_not_call",
    "call_transcript": "Customer requested no further calls."
}

persist_call(state)

print("Do Not Call preference saved successfully!")