from ml_engine.matching.transformer_model import (
    generate_transformer_embeddings
)

texts = [
    "Developed REST APIs using Python and Django.",
    "Built backend services using Python web frameworks."
]

embeddings = generate_transformer_embeddings(texts)

print("Embedding shape:", embeddings.shape)
print("First embedding dimensions:", embeddings[0][:10])