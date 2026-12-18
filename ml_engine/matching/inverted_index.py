
from collections import defaultdict


def build_inverted_index(documents):
    inverted_index = defaultdict(list)

    for doc_id, document in enumerate(documents):
        tokens = set(document.lower().split())

        for token in tokens:
            inverted_index[token].append(doc_id)

    return dict(inverted_index)


def search_inverted_index(inverted_index, query):
    query_tokens = set(query.lower().split())

    matching_documents = set()

    for token in query_tokens:
        matching_documents.update(
            inverted_index.get(token, [])
        )

    return sorted(matching_documents)
