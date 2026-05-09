# import json
# import re

# QUERY_MAP_PATH = "app/sql/query_map.json"

# with open(QUERY_MAP_PATH) as f:
#     QUERY_MAP = json.load(f)


# def clean_text(text):
#     return re.sub(r"[^a-z0-9 ]", "", text.lower())


# def get_question_id(user_query):

#     user_query = clean_text(user_query)

#     best_match = None
#     best_score = 0

#     for qid, data in QUERY_MAP.items():

#         q_text = clean_text(data["question"])

#         score = 0

#         # keyword scoring
#         for word in q_text.split():
#             if word in user_query:
#                 score += 1

#         if score > best_score:
#             best_score = score
#             best_match = qid

#     # NEVER FAIL — fallback
#     if best_match:
#         return best_match

#     # default safe fallback
#     return list(QUERY_MAP.keys())[0]
import json
from difflib import SequenceMatcher


def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()


def get_question_id(user_query, QUERY_MAP):

    user_query = user_query.lower().strip()

    best_match = None
    best_score = 0

    for qid, item in QUERY_MAP.items():

        q_text = item["question"].lower()

        score = similarity(user_query, q_text)

        # keyword scoring boost
        for word in q_text.split():
            if word in user_query:
                score += 0.05

        if score > best_score:
            best_score = score
            best_match = qid

    # return best match
    if best_match:
        return best_match

    # safe fallback
    return list(QUERY_MAP.keys())[0]