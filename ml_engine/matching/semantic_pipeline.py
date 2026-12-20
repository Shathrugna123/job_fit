
from ml_engine.matching.embedding_matcher import (
    generate_embeddings
)

from sklearn.metrics.pairwise import cosine_similarity


def rank_documents(documents, query):

    # Generate document embeddings
    document_embeddings = generate_embeddings(documents)

    # Generate query embedding
    query_embedding = generate_embeddings([query])

    # Calculate similarity
    scores = cosine_similarity(
        query_embedding,
        document_embeddings
    )[0]

    # Rank documents
    ranked_results = sorted(
        enumerate(scores),
        key=lambda item: item[1],
        reverse=True
    )

    results = []

    for document_id, score in ranked_results:
        results.append({
            "document_id": document_id,
            "semantic_score": round(float(score), 4)
        })

    return results
