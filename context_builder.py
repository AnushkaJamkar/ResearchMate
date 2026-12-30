
def build_context(results):

    context_parts = []

    for index, result in enumerate(
        results, start=1
    ):

        context_part = (
            f"Source {index}\n"
            f"File: {result['source']}\n"
            f"Page: {result['page_number']}\n"
            f"Content: {result['text']}"
        )

        context_parts.append(context_part)

    context = "\n\n".join(context_parts)

    return context


if __name__ == "__main__":

    from chroma_store import get_collection
    from chroma_search import chroma_search

    collection = get_collection()

    query = input("Enter question: ")

    results = chroma_search(
        query,
        collection
    )

    if results:

        context = build_context(results)

        print("\nGenerated Context:\n")
        print(context)

    else:

        print("No relevant context found.")
