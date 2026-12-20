
import numpy as np

from ml_engine.matching.embedding_matcher import generate_embeddings
from ml_engine.matching.embedding_store import (
    save_embeddings,
    load_embeddings
)

documents = [
    "Python Django backend developer",
    "SAP ABAP developer"
]

# Generate embeddings
embeddings = generate_embeddings(documents)

# Save embeddings
save_embeddings(
    embeddings,
    "dataset/embeddings/test_embeddings.npy"
)

print("Embeddings saved successfully.")

# Load embeddings
loaded_embeddings = load_embeddings(
    "dataset/embeddings/test_embeddings.npy"
)

print("Loaded shape:", loaded_embeddings.shape)

# Verify
print(
    "Storage verification:",
    np.allclose(embeddings, loaded_embeddings)
)
