from sqlalchemy import create_engine, text, insert, MetaData, Table
from sqlalchemy.exc import SQLAlchemyError
from config.settings import MYSQL_URI

class MySQLConnection:
    def __init__(self):
        self.engine = None

    def connect(self):
        if self.engine:
            return self.engine

        try:
            self.engine = create_engine(MYSQL_URI)

            with self.engine.connect() as connection:
                connection.execute(text("SELECT 1"))

            print("MySQL connected successfully.")
            return self.engine
        except SQLAlchemyError as e:
            print(f"MySQL Connection Failed: {e}")
            raise

    def execute_query(self, query: str, parameters=None):
        self.connect()

        try:
            with self.engine.begin() as connection:
                connection.execute(text(query), parameters or {})
        except SQLAlchemyError as e:
            print(f"MySQL Query Error: {e}")
            raise

    def fetch_query(self, query: str, parameters=None):
        self.connect()

        try:
            with self.engine.connect() as connection:
                result = connection.execute(text(query), parameters or {})

                return [dict(row._mapping) for row in result]
        except SQLAlchemyError as e:
            print(f"MySQL Fetch Error: {e}")
            raise

    def bulk_insert(self, table_name: str, documents: list[dict]):
        self.connect()

        if not documents: return

        documents = self.normalize_documents(documents)

        try:
            metadata = MetaData()

            table = Table(
                table_name,
                metadata,
                autoload_with=self.engine,
            )

            with self.engine.begin() as connection:
                connection.execute(insert(table), documents)

            print(f"{len(documents)} rows inserted into '{table_name}'.")
        except SQLAlchemyError as e:
            print(f"MySQL Bulk Insert Error: {e}")
            raise

    def normalize_documents(self, documents: list[dict]) -> list[dict]:
        all_keys = set()
        for document in documents:
            all_keys.update(document.keys())

        normalized = []
        for document in documents:
            row = {}
            for key in all_keys: row[key] = document.get(key, None)

            normalized.append(row)

        return normalized