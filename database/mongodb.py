import os
from urllib.parse import quote_plus
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

def get_database():
    username = quote_plus(os.getenv("MONGO_USER", ""))
    password = quote_plus(os.getenv("MONGO_PASSWORD", ""))

    uri = (
        f"mongodb://{username}:{password}"
        "@localhost:27017/?authSource=admin"
    )

    client = MongoClient(uri)
    return client["shramii_logs"]