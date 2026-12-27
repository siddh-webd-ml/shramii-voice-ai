
from rag.answer_agent import answer_customer_question

questions = [
    "What is the washing machine inspection charge?",
    "How much will it cost to repair my washing machine motor?"
]

for question in questions:
    print("\nCustomer:", question)

    result = answer_customer_question(question)

    print("Agent:", result["answer"])
    print("Human escalation:", result["needs_human"])
    print("Reason:", result["reason"])
    print("Sources:", result["sources"])
