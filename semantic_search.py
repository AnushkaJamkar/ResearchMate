
import numpy as np

from sklearn.metrics.pairwise import cosine_similarity
from embedding_generator import generate_embeddings
from vector_store import load_data
from query_processor import preprocess_query


def semantic_search(
    query,
    chunks,
    embeddings,
    top_k=3,
    min_score=0.45
):

    processed_query = preprocess_query(query)

    print("Processed query:", processed_query)

    query_embedding = generate_embeddings(
        [processed_query]
    )

    scores = cosine_similarity(
        query_embedding,
        embeddings
    )[0]

    top_indices = np.argsort(scores)[::-1][:top_k]

    results = []

    for index in top_indices:

        if scores[index] < min_score:
            continue

        results.append({
            "chunk_id": chunks[index]["chunk_id"],
            "page_number": chunks[index]["page_number"],
            "text": chunks[index]["text"],
            "score": float(scores[index])
        })

    return results


if __name__ == "__main__":

    chunks, embeddings = load_data()

    print("\nWelcome to ResearchMate")
    print("Document chunks:", len(chunks))
    print("Type 'exit' to close the application.")

    while True:

        query = input("\nAsk your question: ").strip()

        if query.lower() == "exit":
            print("Thank you for using ResearchMate.")
            break

        if not query:
            print("Question cannot be empty.")
            continue

        results = semantic_search(
            query,
            chunks,
            embeddings
        )

        if not results:
            print(
                "No sufficiently relevant information "
                "found in the document."
            )
            continue

        for rank, result in enumerate(results, start=1):

            print(f"\nResult {rank}")
            print("Page:", result["page_number"])
            print("Similarity:", round(result["score"], 4))
            print("Text:", result["text"])
            print("-" * 50)
