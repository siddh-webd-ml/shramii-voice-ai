
from agents.graph import agent_graph

result = agent_graph.invoke({
    "customer_question": "How much does washing machine motor replacement cost?"
})

print("\nRAG GRAPH RESULT")
print("Answer:", result.get("rag_answer"))
print("Human escalation:", result.get("human_escalation"))
print("Reason:", result.get("rag_reason"))
print("Sources:", result.get("rag_sources"))
