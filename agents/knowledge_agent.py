from rag.answer_agent import answer_customer_question


def knowledge_agent(state: dict) -> dict:
    question = state.get("customer_question", "")

    result = answer_customer_question(question)

    return {
        "rag_answer": result["answer"],
        "rag_sources": result["sources"],
        "rag_reason": result["reason"],
        "human_escalation": result["needs_human"],
        "decision": (
            "human_escalation"
            if result["needs_human"]
            else "answer_customer"
        ),
        "decision_reason": result["reason"],
    }