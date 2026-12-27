from agents.graph import agent_graph

state = {
    "customer_id": "C010",
    "visit_id": None,
    "call_response": "1"
}

result = agent_graph.invoke(state)

print("Graph Result")
print("Call status:", result.get("call_status"))
print("Next agent:", result.get("next_agent"))
print("Decision:", result.get("decision"))

assert result.get("call_status") == "blocked_do_not_call"
assert result.get("decision") is None

print("Graph Do Not Call protection PASSED!")