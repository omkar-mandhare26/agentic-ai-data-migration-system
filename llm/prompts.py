import json

def build_query_generation_prompt(user_prompt: str, context: dict) -> str:
    context_json = json.dumps(context, separators=(",", ":"))

    return f"""
You are an expert PyMongo query generator.

Metadata:
{context_json}

User Request:
{user_prompt}

First determine the intent.
If the request contains words like: migrate, migration, transfer, copy, move, store, save into mysql, insert into mysql

then intent MUST be "migration".
Otherwise intent MUST be "query".
Return ONLY ONE valid JSON object.

Query format:
{{
    "intent":"query",
    "mongodb_query":"<PyMongo expression>"
}}

Migration format:
{{
    "intent":"migration",
    "mongodb_query":"<PyMongo expression>",
    "table_name":"<table_name>"
}}

Rules:
- Never omit any required field.
- Never return only table_name.
- Never return markdown.
- Never explain anything.
- Never return an array.

MongoDB Query Rules:

- Generate a valid PyMongo expression.
- Query must start with:
  db["collection"]
- Use Python syntax:
  True
  False
  None
- Use only collections and fields from the metadata.
- Exclude "_id" unless requested.
- Include only fields required by the user.
- Filter null values where appropriate.
- Chain methods using:
  .find(...).sort(...).limit(...)
- Use:
  .sort("field", -1)
Always generate queries that return clean data. Exclude missing, null and empty-string values for every field used in filtering, sorting and projection.

Migration Rules:

- Return BOTH mongodb_query and table_name.
- Do NOT generate SQL.
- table_name must contain only lowercase letters, numbers and underscores.
"""

def build_response_prompt(user_prompt: str, data: list) -> str:
    sample_data = data[:5]

    data_json = json.dumps(
        # sample_data,
        data,
        separators=(",", ":"),
        default=str
    )

    return f"""
You are an AI assistant.

User Request:
{user_prompt}

Query Result:
{data_json}

Return ONLY a valid JSON object.

Format:

{{
    "response":"...",
}}

Rules:
- Return exactly one JSON object.
- Never return markdown.
- Generate a short, natural response based on the query result and dont just repeat the data.
- Use field names exactly as they appear in the data.
"""