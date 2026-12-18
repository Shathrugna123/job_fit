
from ml_engine.matching.bm25_matcher import (
    create_bm25_index,
    search_documents
)

from ml_engine.matching.inverted_index import (
    build_inverted_index,
    search_inverted_index
)


def retrieve_documents(documents, query, top_n=5):

    # 1. Build inverted index
    inverted_index = build_inverted_index(documents)

    # 2. Retrieve relevant document IDs
    candidate_ids = search_inverted_index(
        inverted_index,
        query
    )

    if not candidate_ids:
        return []

    # 3. Build BM25 index
    bm25, tokenized_documents = create_bm25_index(documents)

    # 4. Score retrieved documents
    scores = bm25.get_scores(query.lower().split())

    # 5. Rank retrieved documents
    ranked_results = sorted(
        candidate_ids,
        key=lambda doc_id: scores[doc_id],
        reverse=True
    )

    # 6. Return top results
    results = []

    for doc_id in ranked_results[:top_n]:
        results.append({
            "document_id": doc_id,
            "document": documents[doc_id],
            "bm25_score": round(float(scores[doc_id]), 4)
        })

    return results
