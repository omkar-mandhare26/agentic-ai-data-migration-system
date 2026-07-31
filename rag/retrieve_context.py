from pathlib import Path
import json

class ContextRetriever:
    def __init__(self):
        metadata_path = (
            Path(__file__).parent.parent
            / "source"
            / "database_metadata.json"
        )

        with open(metadata_path, "r", encoding="utf-8") as file:
            self.metadata = json.load(file)

    def retrieve(self, user_prompt: str) -> dict:
        prompt = user_prompt.lower()
        collection_scores = {}

        for collection_name, collection_info in self.metadata["collections"].items():
            score = 0

            if collection_name.lower() in prompt:
                score += 5

            for field in collection_info["fields"]:
                field_lower = field.lower()

                if field_lower in prompt:
                    score += 2
                else:
                    for word in field_lower.replace(".", " ").split():
                        if word in prompt:
                            score += 1

            if score > 0:
                collection_scores[collection_name] = score

        if not collection_scores:
            return self.metadata

        sorted_collections = sorted(
            collection_scores.items(),
            key=lambda item: item[1],
            reverse=True,
        )

        relevant_collections = {}

        for collection_name, _ in sorted_collections[:2]:
            relevant_collections[collection_name] = self.metadata["collections"][
                collection_name
            ]

        return {
            "database": self.metadata["database"],
            "collections": relevant_collections,
        }