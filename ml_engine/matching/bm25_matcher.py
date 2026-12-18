
from rank_bm25 import BM25Okapi


def tokenize_documents(documents):
    tokenized_documents = []

    for document in documents:
        tokens = document.lower().split()
        tokenized_documents.append(tokens)

    return tokenized_documents


def create_bm25_index(documents):
    tokenized_documents = tokenize_documents(documents)

    bm25 = BM25Okapi(tokenized_documents)

    return bm25, tokenized_documents


def search_documents(bm25, tokenized_documents, query, top_n=5):
    tokenized_query = query.lower().split()

    scores = bm25.get_scores(tokenized_query)

    ranked_results = sorted(
        enumerate(scores),
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_results[:top_n]
