
from ml_engine.matching.embedding_matcher import (
    generate_embeddings,
    calculate_semantic_similarity
)

documents = [
    "Built REST APIs using Django and Python.",
    "Backend development using Python web frameworks."
]

# Generate embeddings
embeddings = generate_embeddings(documents)

print("Embedding shape:", embeddings.shape)

# Calculate semantic similarity
score = calculate_semantic_similarity(embeddings)

print("Semantic similarity:", score)
