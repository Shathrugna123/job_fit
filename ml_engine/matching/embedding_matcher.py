
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def generate_embeddings(documents):
    embeddings = model.encode(
        documents,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings


def calculate_semantic_similarity(embeddings):
    similarity = cosine_similarity(
        embeddings[0:1],
        embeddings[1:2]
    )

    return round(float(similarity[0][0]), 4)
