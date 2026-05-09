# Job Analytics Fine-Tuned LLM (Starter Project)

This project is a **starter implementation** of a ChatGPT-like analytics assistant that:

- Maps user questions to **Question IDs** (Q1..Q50) via a fine-tuned model
- Maps Question IDs to SQL queries
- Executes SQL against CSV data using DuckDB
- Returns results to a Streamlit UI with simple visualizations

## Quick start

### 1) Install dependencies
```bash
pip install -r requirements.txt
```

### 2) Set OpenAI API key
Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

### 3) Run backend
```bash
uvicorn app.main:app --reload
```

### 4) Run frontend
```bash
streamlit run frontend/streamlit_app.py
```

## Fine-tuning flow (overview)

1. Create `app/finetune/training_data.jsonl`
2. Upload + start fine-tune job using `app/finetune/train_model.py`
3. Put the resulting model id in `app/core/llm_router.py`

## Notes

- This is a clean starter hierarchy you can extend.
- Add your 50 questions in `app/sql/query_map.json`.
