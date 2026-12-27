
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI

from rag.retriever import build_vector_store, retrieve_context

load_dotenv()


class RAGResponse(BaseModel):
    answer: str = Field(description="Answer based only on retrieved knowledge")
    needs_human: bool = Field(description="True if information is missing or unclear")
    reason: str = Field(description="One-line reason for the decision")


def answer_customer_question(question: str) -> dict:
    vector_store = build_vector_store()

    documents = retrieve_context(question, vector_store)

    context = "\n\n".join(
        f"Source: {doc['source']}\n{doc['content']}"
        for doc in documents
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0
    )

    structured_llm = llm.with_structured_output(RAGResponse)

    prompt = f"""
You are Shramii's customer service assistant.

Answer the customer's question using ONLY the knowledge provided below.

Rules:
1. Never invent prices, policies or service information.
2. Inspection charges are not the same as repair charges.
3. If the customer asks for a repair or spare-part price that is not
   explicitly available, set needs_human to true.
4. If the information is missing or unclear, set needs_human to true.
5. For urgent electrical safety issues, set needs_human to true.
6. Keep the answer short and customer-friendly.

KNOWLEDGE:
{context}

CUSTOMER QUESTION:
{question}
"""

    response = structured_llm.invoke(prompt)

    return {
        "answer": response.answer,
        "needs_human": response.needs_human,
        "reason": response.reason,
        "sources": [doc["source"] for doc in documents]
    }
