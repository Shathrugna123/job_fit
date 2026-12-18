
from ml_engine.matching.retrieval_pipeline import retrieve_documents

documents = [
    "Python Django backend developer with MySQL experience",
    "Java Spring Boot developer with microservices experience",
    "Python machine learning engineer with PyTorch experience",
    "Frontend developer with React JavaScript and CSS",
    "Python Django REST API developer"
]

query = "Python Django backend developer"

results = retrieve_documents(
    documents,
    query,
    top_n=3
)

print("\nTop Matching Documents:\n")

for rank, result in enumerate(results, start=1):
    print(f"Rank: {rank}")
    print(f"Document ID: {result['document_id']}")
    print(f"BM25 Score: {result['bm25_score']}")
    print(f"Document: {result['document']}")
    print("-" * 50)

