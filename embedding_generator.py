from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2",
    device="cpu"
)


def generate_embeddings(texts):
    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True
    )

    return embeddings


if __name__ == "__main__":
    sentences = [
        "I love programming",
        "I enjoy writing code"
    ]

    embeddings = generate_embeddings(sentences)

    print("Embedding shape:", embeddings.shape)