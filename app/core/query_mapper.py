import json

class QueryMapper:
    def __init__(self, path="app/sql/query_map.json"):
        with open(path, "r") as f:
            self.mapping = json.load(f)

    def get_sql(self, question_id: str) -> str:
        if question_id not in self.mapping:
            raise KeyError(f"Unknown question id: {question_id}")
        return self.mapping[question_id]
