from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

texts = [
    "Developed REST APIs using Python and Django.",
    "Built backend services using Python web frameworks.",
    "Developed SAP ABAP reports and SAP applications."
]

models = {
    "MiniLM": "sentence-transformers/all-MiniLM-L6-v2",
    "MPNet": "sentence-transformers/all-mpnet-base-v2"
}

for model_name, model_path in models.items():

    print(f"\nTesting {model_name}")

    model = SentenceTransformer(model_path)

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    similarity = cosine_similarity(
        embeddings[0:1],
        embeddings[1:3]
    )

    print("Embedding shape:", embeddings.shape)
    print("Python backend similarity:", round(float(similarity[0][0]), 4))
    print("SAP similarity:", round(float(similarity[0][1]), 4))