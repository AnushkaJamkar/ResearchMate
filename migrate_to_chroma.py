
from vector_store import load_data
from chroma_store import get_collection
import time


def migrate_data():

    start_time = time.perf_counter()

    chunks, embeddings = load_data()

    if len(chunks) != len(embeddings):
        raise ValueError(
            "Chunks and embeddings count mismatch."
        )

    collection = get_collection()

    batch_size = 500

    total_chunks = len(chunks)

    print("Starting migration...")
    print("Total chunks:", total_chunks)

    for start in range(0, total_chunks, batch_size):

        end = min(start + batch_size, total_chunks)

        batch_chunks = chunks[start:end]

        batch_embeddings = embeddings[start:end]

        ids = []
        documents = []
        metadatas = []

        for chunk in batch_chunks:

            ids.append(
                f"sample_{chunk['chunk_id']}"
            )

            documents.append(
                chunk["text"]
            )

            metadatas.append({
                "chunk_id": chunk["chunk_id"],
                "page_number": chunk["page_number"],
                "source": "sample.pdf"
            })

        collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=batch_embeddings.tolist(),
            metadatas=metadatas
        )

        print(f"Migrated {end}/{total_chunks} chunks")

    print("\nMigration completed successfully.")
    print("Database records:", collection.count())

    print(
        "Total time:",
        round(time.perf_counter() - start_time, 2),
        "seconds"
    )


if __name__ == "__main__":

    migrate_data()
