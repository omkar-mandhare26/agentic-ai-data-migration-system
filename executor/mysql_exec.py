from database.mysql import MySQLConnection

class MySQLExecutor:
    def __init__(self):
        self.mysql = MySQLConnection()
        self.mysql.connect()

    def migrate(self, table_name: str, documents: list[dict]):
        if not documents:
            return []

        create_table_query = self.generate_create_table_query(
            table_name,
            documents[0]
        )

        self.mysql.execute_query(create_table_query)

        valid_documents = [
            doc for doc in documents
            if self.is_compatible(doc, documents[0])
        ]

        self.mysql.bulk_insert(table_name, valid_documents)

        return self.mysql.fetch_query(
            f"SELECT * FROM `{table_name}` LIMIT 10"
        )

    def generate_create_table_query(self, table_name: str, sample_document: dict):
        columns = ["id INT AUTO_INCREMENT PRIMARY KEY"]

        for field, value in sample_document.items():
            columns.append(f"`{field}` {self.get_sql_type(value)}")

        return f"""
CREATE TABLE IF NOT EXISTS `{table_name}` (
    {", ".join(columns)}
);
"""

    def get_sql_type(self, value):
        if isinstance(value, bool):
            return "BOOLEAN"

        if isinstance(value, int):
            return "INT"

        if isinstance(value, float):
            return "FLOAT"

        if isinstance(value, str):
            return "VARCHAR(255)" if len(value) <= 255 else "TEXT"

        return "TEXT"

    def is_compatible(self, document: dict, sample_document: dict):
        for field, sample_value in sample_document.items():

            if field not in document:
                continue

            value = document[field]

            if value is None:
                continue

            if not isinstance(value, type(sample_value)):
                print(f"Skipping row due to '{field}': {value}")
                return False

        return True