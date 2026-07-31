from database.mongodb import MongoDBConnection
import json

mongo = MongoDBConnection()
db = mongo.db

def extract_fields(document, parent=""):
    fields = {}

    if not isinstance(document, dict):
        return fields

    for key, value in document.items():
        field = f"{parent}.{key}" if parent else key

        if isinstance(value, dict):
            fields[field] = "object"
            fields.update(extract_fields(value, field))
        elif isinstance(value, list):
            if value:
                first = value[0]
                if isinstance(first, dict):
                    fields[field] = "array<object>"
                    fields.update(extract_fields(first, field))
                else:
                    fields[field] = f"array<{type(first).__name__}>"
            else:
                fields[field] = "array"
        else:
            fields[field] = type(value).__name__
    return fields

metadata = {"database": db.name, "collections": {}}

for collection_name in db.list_collection_names():
    collection = db[collection_name]
    metadata["collections"][collection_name] = {
        "document_count": collection.count_documents({}),
        "fields": extract_fields(collection.find_one() or {})
    }

with open("source/database_metadata.json", "w") as file:
    json.dump(metadata, file, indent=4)

print("Schema saved to source/database_metadata.json")

mongo.close()