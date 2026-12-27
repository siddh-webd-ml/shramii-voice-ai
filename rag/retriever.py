
from pathlib import Path

from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_FILES = [
    BASE_DIR / "faq.md",
    BASE_DIR / "price_list.md",
]


def load_documents():
    documents = []

    for file_path in KNOWLEDGE_FILES:
        content = file_path.read_text(encoding="utf-8")

        # Split Markdown into sections using headings.
        sections = content.split("\n## ")

        for index, section in enumerate(sections):
            section = section.strip()

            if section:
                documents.append(
                    Document(
                        page_content=section,
                        metadata={
                            "source": file_path.name,
                            "section": index,
                        },
                    )
                )

    return documents


def build_vector_store():
    documents = load_documents()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env")

    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001",
        google_api_key=api_key
    )

    vector_store = InMemoryVectorStore.from_documents(
        documents=documents,
        embedding=embeddings,
    )

    return vector_store


def retrieve_context(question: str, vector_store, k: int = 3):
    results = vector_store.similarity_search(question, k=k)

    return [
        {
            "content": document.page_content,
            "source": document.metadata["source"],
        }
        for document in results
    ]
