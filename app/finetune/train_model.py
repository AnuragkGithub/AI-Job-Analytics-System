from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

# 1) Upload file
file_obj = client.files.create(
    file=open("app/finetune/training_data.jsonl", "rb"),
    purpose="fine-tune"
)

# 2) Create fine-tuning job
job = client.fine_tuning.jobs.create(
    training_file=file_obj.id,
    model="gpt-4o-mini"
)

print("Fine-tuning job created:", job.id)
print("Check status in your OpenAI dashboard.")
