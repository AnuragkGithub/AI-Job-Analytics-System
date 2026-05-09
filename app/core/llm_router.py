from difflib import SequenceMatcher


# =============================
# NORMALIZE TEXT
# =============================
def normalize(text):
    return " ".join(text.lower().strip().split())


# =============================
# SIMILARITY FUNCTION
# =============================
def similarity(a, b):
    return SequenceMatcher(None, normalize(a), normalize(b)).ratio()


# =============================
# MAIN ROUTER
# =============================
def get_question_id(user_query, QUERY_MAP):

    user_query_norm = normalize(user_query)

    # -------------------------------------------------
    # 1️⃣ EXACT MATCH (VERY IMPORTANT)
    # -------------------------------------------------
    for qid, item in QUERY_MAP.items():
        if user_query_norm == normalize(item["question"]):
            return qid

    # -------------------------------------------------
    # 2️⃣ BEST SIMILARITY MATCH
    # -------------------------------------------------
    best_match = None
    best_score = 0

    for qid, item in QUERY_MAP.items():

        score = similarity(user_query_norm, item["question"])

        if score > best_score:
            best_score = score
            best_match = qid

    # -------------------------------------------------
    # 3️⃣ THRESHOLD CONTROL
    # -------------------------------------------------
    THRESHOLD = 0.75   # ⭐ adjust if needed

    if best_score >= THRESHOLD:
        return best_match

    # -------------------------------------------------
    # 4️⃣ NO GOOD MATCH
    # -------------------------------------------------
    return None