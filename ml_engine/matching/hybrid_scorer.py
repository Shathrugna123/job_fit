
def normalize_scores(scores):

    if not scores:
        return []

    min_score = min(scores)
    max_score = max(scores)

    if max_score == min_score:
        return [0.0 for _ in scores]

    normalized = [
        (score - min_score) / (max_score - min_score)
        for score in scores
    ]

    return [round(score, 4) for score in normalized]


def calculate_hybrid_score(
    tfidf_score,
    bm25_score,
    semantic_score,
    transformer_score,
    bert_score
):

    weights = {
        "tfidf": 0.15,
        "bm25": 0.15,
        "semantic": 0.20,
        "transformer": 0.25,
        "bert": 0.25
    }

    hybrid_score = (
        tfidf_score * weights["tfidf"]
        + bm25_score * weights["bm25"]
        + semantic_score * weights["semantic"]
        + transformer_score * weights["transformer"]
        + bert_score * weights["bert"]
    )

    return round(hybrid_score, 4)
