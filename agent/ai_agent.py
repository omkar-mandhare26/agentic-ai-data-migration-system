from llm.prompts import build_query_generation_prompt, build_response_prompt
from rag.retrieve_context import ContextRetriever
from transformer.transformer import DataTransformer
from executor.mongodb_exec import MongoExecutor
from executor.mysql_exec import MySQLExecutor
from llm.openai_client import OpenAIClient
import json

class AIAgent:
    def __init__(self):
        self.retriever = ContextRetriever()
        self.llm = OpenAIClient()

        self.mongo_executor = MongoExecutor()
        self.mysql_executor = MySQLExecutor()

        self.transformer = DataTransformer()

    def run(self, user_prompt: str):
        context = self.retriever.retrieve(user_prompt)
        # print("\n------------- Context -------------")
        # print(context)

        prompt = build_query_generation_prompt(user_prompt=user_prompt, context=context)
        response = self.llm.chat(prompt)

        # print("\n------------- QUERY LLM RESPONSE -------------")
        # print(response)

        response_json = json.loads(response)
        intent = response_json["intent"]

        if intent == "query":
            mongo_query = response_json["mongodb_query"]
            mongo_result = self.mongo_executor.execute(mongo_query)

            # print("\n------------- MONGODB RESULT -------------")
            # print(mongo_result)

            transformed_data = self.transformer.transform(mongo_result)

            # print("\n------------- transformed_data RESULT -------------")
            # print(transformed_data)

            response_prompt = build_response_prompt(user_prompt=user_prompt, data=transformed_data)

            final_response = self.llm.chat(response_prompt)
            final_response_json = json.loads(final_response)

            # print("\n------------- RESPONSE LLM -------------")
            # print(final_response)

            return {
                "intent": "query",
                "mongodb_query": mongo_query,
                "response": final_response_json["response"],
                "data": transformed_data,
            }

        elif intent == "migration":
            mongo_query = response_json["mongodb_query"]
            table_name = response_json["table_name"]

            mongo_result = self.mongo_executor.execute(mongo_query)
            transformed_data = self.transformer.transform(mongo_result)

            mysql_result = self.mysql_executor.migrate(
                table_name=table_name,
                documents=transformed_data,
            )

            response_prompt = build_response_prompt(
                user_prompt=user_prompt,
                data=mysql_result,
            )

            final_response = self.llm.chat(response_prompt)
            final_response_json = json.loads(final_response)

            # print("\n------------- RESPONSE LLM -------------")
            # print(final_response)

            return {
                "intent": "migration",
                "mongodb_query": mongo_query,
                "table_name": table_name,
                "rows_inserted": len(transformed_data),
                "response": final_response_json["response"],
                "result": mysql_result,
            }

        else:
            raise ValueError(f"Unknown intent: {intent}")