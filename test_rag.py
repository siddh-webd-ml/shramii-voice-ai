
from rag.retriever import build_vector_store, retrieve_context

if __name__ == "__main__":
    print("Building RAG knowledge base...")

    vector_store = build_vector_store()

    question = "How much does washing machine inspection cost?"

    results = retrieve_context(question, vector_store)

    print("\nRetrieved information:")

    for result in results:
        print("\nSource:", result["source"])
        print(result["content"])
