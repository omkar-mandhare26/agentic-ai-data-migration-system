from bson import ObjectId
from datetime import datetime

class DataTransformer:
    def transform(self, documents: list[dict]) -> list[dict]:
        transformed = []

        for document in documents:
            row = {}
            self.flatten(document, row)

            row.pop("_id", None)
            transformed.append(row)

        return transformed

    def flatten(self, data: dict, output: dict, parent_key: str = ""):
        for key, value in data.items():
            field_name = f"{parent_key}_{key}" if parent_key else key

            if isinstance(value, dict):  self.flatten(value, output, field_name)
            elif isinstance(value, list):
                output[field_name] = (
                    ", ".join(map(str, value))
                    if value else None
                )
            elif isinstance(value, datetime): output[field_name] = value.strftime("%Y-%m-%d %H:%M:%S")
            elif isinstance(value, ObjectId): output[field_name] = str(value)
            elif value == "": output[field_name] = None
            else: output[field_name] = value