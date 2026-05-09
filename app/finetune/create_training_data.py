import json

# Example training examples. Replace with your 50 real questions.
examples = [
    {"user": "Show total jobs", "assistant": "Q1"},
    {"user": "List jobs", "assistant": "Q2"},
    {"user": "Show jobs by status", "assistant": "Q3"},
]

SYSTEM = "Map the user question to a question id like Q1, Q2, ... Return ONLY the id."

with open("app/finetune/training_data.jsonl", "w") as f:
    for ex in examples:
        row = {
            "messages": [
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": ex["user"]},
                {"role": "assistant", "content": ex["assistant"]},
            ]
        }
        f.write(json.dumps(row) + "\n")

print("Created app/finetune/training_data.jsonl")
