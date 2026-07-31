from database.mongodb import MongoDBConnection

class MongoExecutor:
    def __init__(self):
        self.mongo = MongoDBConnection()

    def execute(self, query: str):
        try:
            db = self.mongo.db

            result = eval(
                query,
                {"__builtins__": {}},
                {"db": db},
            )

            return list(result)
        except Exception as e:
            print("error occurred")
            return []