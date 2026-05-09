from fastapi import FastAPI, HTTPException
from app.core.sql_engine import SQLEngine
from app.core.query_mapper import QueryMapper
from app.core.llm_router import get_question_id
app = FastAPI(title="Job Analytics API")

sql_engine = SQLEngine()
mapper = QueryMapper()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(q: str):

    user_query = q.lower().strip()

    # ---------- EXACT MATCH ----------
    qid = None
    for key, value in mapper.mapping.items():
         question = value["question"].lower().strip()

    # exact match
         if question == user_query:
           qid = key
           break

    # ⭐ fallback contains match (VERY IMPORTANT)
         if len(user_query.split()) >= 4:
            if user_query in question or question in user_query:
               qid = key
               break

    # ---------- IF NOT FOUND → SUGGEST ----------
    if qid is None:

        suggestions = []

        for value in mapper.mapping.values():
            question = value["question"]
            if any(len(word) > 2 and word in question.lower()for word in user_query.split()):
                suggestions.append(question)
        if not suggestions:
            return {
            "status": "suggestions",
            "suggestions": ["No close matches found"]
        }

        return {
            "status": "suggestions",
            "suggestions": suggestions[:5]
        }

    # ---------- RUN SQL ----------
    sql = mapper.mapping[qid]["sql"]
    df = sql_engine.run(sql)

    return {
        "status": "success",
        "question_id": qid,
        "sql": sql,
        "charts": mapper.mapping[qid]["charts"],
        "data": df.to_dict(orient="records")
    }