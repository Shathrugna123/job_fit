
from ml_engine.matching.semantic_pipeline import rank_documents

documents = [
    "SAP ABAP developer with SAP HANA, CDS and OData experience.",
    "Java developer using Spring Boot and REST APIs.",
    "Python machine learning engineer using PyTorch and scikit-learn.",
    "SAP technical consultant with ABAP and SAP Fiori experience."
]

query = """
Looking for an SAP ABAP developer with experience in
SAP HANA, CDS views, OData and SAP Fiori.
"""

results = rank_documents(
    documents,
    query
)

print("\n========== SEMANTIC SEARCH RESULTS ==========\n")

for rank, result in enumerate(results, start=1):
    print(f"Rank: {rank}")
    print(f"Document ID: {result['document_id']}")
    print(f"Semantic Score: {result['semantic_score']}")
    print(f"Document: {documents[result['document_id']]}")
    print("-" * 50)
