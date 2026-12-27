from agents.graph import agent_graph

result = agent_graph.invoke({
    "customer_id": "C005",
    "visit_id": 5,
    "call_response": "7"
})

print("Call status:", result.get("call_status"))
print("Transcript:", result.get("call_transcript"))