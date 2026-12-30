
import time

from chroma_store import get_collection
from chroma_search import chroma_search
from context_builder import build_context
from prompt_builder import build_prompt
from llm_generator import generate_answer


def ask_question(question, collection):

    start_time = time.perf_counter()

    print("\nSearching document...")

    results = chroma_search(
        question,
        collection
    )

    if not results:

        return {
            "answer": (
                "No sufficiently relevant information "
                "found in the document."
            ),
            "sources": [],
            "status": "no_context"
        }

    print("Building context...")

    context = build_context(results)

    prompt = build_prompt(
        question,
        context
    )

    print("Generating answer...")

    answer = generate_answer(prompt)

    if not answer:

        return {
            "answer": "AI service temporarily unavailable.",
            "sources": [],
            "status": "error"
        }

    sources = []

    for index, result in enumerate(results, start=1):

        sources.append({
            "source_id": index,
            "file": result["source"],
            "page": result["page_number"],
            "similarity": round(result["score"], 4)
        })

    elapsed_time = time.perf_counter() - start_time

    return {
        "answer": answer,
        "sources": sources,
        "response_time": round(elapsed_time, 2),
        "status": "success"
    }


if __name__ == "__main__":

    collection = get_collection()

    print("\nWelcome to ResearchMate AI")
    print("Indexed chunks:", collection.count())
    print("Type 'exit' to close.")

    while True:

        question = input("\nAsk your question: ").strip()

        if question.lower() == "exit":

            print("Thank you for using ResearchMate.")
            break

        if not question:

            print("Question cannot be empty.")
            continue

        response = ask_question(
            question,
            collection
        )

        print("\nAnswer:\n")
        print(response["answer"])

        if response["sources"]:

            print("\nRetrieved Sources:")

            for source in response["sources"]:

                print(
                    f"[Source {source['source_id']}] "
                    f"{source['file']} - "
                    f"Page {source['page']} "
                    f"(Similarity: {source['similarity']})"
                )

        if "response_time" in response:

            print(
                "\nResponse time:",
                response["response_time"],
                "seconds"
            )

        print("-" * 60)
