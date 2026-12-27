import langchain
import langgraph
import langsmith
import langchain_google_genai
import psycopg
import pymongo

from importlib.metadata import version

print("All imports successful!")

print("LangChain:", version("langchain"))
print("LangGraph:", version("langgraph"))
print("LangSmith:", version("langsmith"))
print("Gemini integration:", version("langchain-google-genai"))

print("Environment verification complete!")