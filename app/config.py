import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
FINETUNED_MODEL = os.getenv("FINETUNED_MODEL", "ft:gpt-4o-mini:REPLACE_ME")
