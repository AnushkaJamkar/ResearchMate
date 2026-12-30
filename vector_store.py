import numpy as np
import json
from pathlib import Path


def save_data(chunks, embeddings):

    storage_path = Path("storage")

    storage_path.mkdir(exist_ok=True)

    np.save(
        storage_path / "embeddings.npy",
        embeddings
    )

    with open(
        storage_path / "chunks.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            chunks,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Data saved successfully.")

def load_data():

    storage_path = Path("storage")

    embeddings = np.load(
        storage_path / "embeddings.npy"
    )

    with open(
        storage_path / "chunks.json",
        "r",
        encoding="utf-8"
    ) as file:

        chunks = json.load(file)

    return chunks, embeddings