from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

transformer_model = SentenceTransformer(MODEL_NAME)


def generate_transformer_embeddings(texts):
    embeddings = transformer_model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings