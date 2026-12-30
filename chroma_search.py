
import time

from chroma_store import get_collection
from embedding_generator import generate_embeddings
from query_processor import preprocess_query


def chroma_search(
    query,
    collection,
    top_k=3,
    min_score=0.45
):

    processed_query = preprocess_query(query)

    print("Processed query:", processed_query)

    query_embedding = generate_embeddings(
        [processed_query]
    )

    if collection.count() == 0:
        return []

    response = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=min(top_k, collection.count()),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    results = []

    for index, distance in enumerate(
        response["distances"][0]
    ):

        similarity = 1 - distance

        if similarity < min_score:
            continue

        metadata = response["metadatas"][0][index]

        results.append({
            "id": response["ids"][0][index],
            "chunk_id": metadata["chunk_id"],
            "page_number": metadata["page_number"],
            "source": metadata["source"],
            "text": response["documents"][0][index],
            "score": similarity
        })

    return results


if __name__ == "__main__":

    collection = get_collection()

    print("\nWelcome to ResearchMate")
    print("Database records:", collection.count())
    print("Search engine: ChromaDB")
    print("Type 'exit' to close.")

    while True:

        query = input("\nAsk your question: ").strip()

        if query.lower() == "exit":
            print("Thank you for using ResearchMate.")
            break

        if not query:
            print("Question cannot be empty.")
            continue

        start_time = time.perf_counter()

        results = chroma_search(
            query,
            collection
        )

        elapsed_time = time.perf_counter() - start_time

        print(
            "Search time:",
            round(elapsed_time, 4),
            "seconds"
        )

        if not results:
            print(
                "No sufficiently relevant information "
                "found in the document."
            )
            continue

        for rank, result in enumerate(results, start=1):

            print(f"\nResult {rank}")
            print("Source:", result["source"])
            print("Page:", result["page_number"])
            print("Similarity:", round(result["score"], 4))
            print("Text:", result["text"])
            print("-" * 50)
