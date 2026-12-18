
from ml_engine.matching.bm25_matcher import (
    create_bm25_index,
    search_documents
)

documents = [
    "Python Django backend developer with MySQL experience",
    "Java Spring Boot developer with microservices experience",
    "Python machine learning engineer with PyTorch experience",
    "Frontend developer with React JavaScript and CSS"
]

query = "Python developer with Django experience"

bm25, tokenized_documents = create_bm25_index(documents)

results = search_documents(
    bm25,
    tokenized_documents,
    query,
    top_n=4
)

for index, score in results:
    print(f"Document {index + 1}: Score = {score:.4f}")
    print(documents[index])
    print()
