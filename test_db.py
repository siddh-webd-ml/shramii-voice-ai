import os
from dotenv import load_dotenv
import psycopg
from pymongo import MongoClient

load_dotenv()

# PostgreSQL connection test
pg_conn = psycopg.connect(
    host=os.getenv("POSTGRES_HOST", "localhost"),
    port=int(os.getenv("POSTGRES_PORT", "5432")),
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)

print("PostgreSQL connection successful!")
pg_conn.close()

# MongoDB connection test
username = os.getenv("MONGO_USER")
password = os.getenv("MONGO_PASSWORD")

mongo_uri = (
    f"mongodb://{username}:{password}"
    "@localhost:27017/?authSource=admin"
)

client = MongoClient(mongo_uri)
client.admin.command("ping")

print("MongoDB connection successful!")
client.close()