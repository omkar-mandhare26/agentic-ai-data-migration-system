from config.settings import OPENAI_API_KEY
from openai import OpenAI
import time

class OpenAIClient:
    def __init__(self):
        if not OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY not found in .env")

        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def chat(self, prompt: str) -> str:
        start = time.time()

        response = self.client.chat.completions.create(
            # model="gpt-5",
            model="gpt-5-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        print(f"Prompt length: {len(prompt)} characters")
        print(f"LLM took {time.time() - start:.2f} seconds")
        return response.choices[0].message.content.strip()