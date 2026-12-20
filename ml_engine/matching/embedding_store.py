
import numpy as np
from pathlib import Path


def save_embeddings(embeddings, file_path):
    file_path = Path(file_path)

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    np.save(file_path, embeddings)


def load_embeddings(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Embedding file not found: {file_path}"
        )

    return np.load(file_path)
