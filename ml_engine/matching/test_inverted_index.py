
from ml_engine.matching.inverted_index import (
    build_inverted_index,
    search_inverted_index
)

documents = [
    "Python Django backend developer",
    "Java Spring Boot developer",
    "Python machine learning engineer",
    "Frontend developer with React"
]

inverted_index = build_inverted_index(documents)

query = "Python developer"

results = search_inverted_index(
    inverted_index,
    query
)

print("Inverted Index:")
print(inverted_index)

print("\nMatching Documents:")

for doc_id in results:
    print(f"Document {doc_id + 1}: {documents[doc_id]}")
