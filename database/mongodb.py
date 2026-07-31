from pymongo.errors import ConnectionFailure
from config.settings import MONGODB_URI
from pymongo import MongoClient

class MongoDBConnection:
    def __init__(self):
        try:
            self.client = MongoClient(MONGODB_URI,serverSelectionTimeoutMS=5000)
            self.client.admin.command("ping")
            self.db = self.client.get_default_database()

            print("MongoDB connected successfully.")
            print(self.client.get_default_database().name)

        except ConnectionFailure as e:
            print(f"MongoDB Connection Failed: {e}")
            raise

    def get_collection(self, collection_name: str):
        return self.db[collection_name]