from document_processor import process_document
from embedding_generator import generate_embeddings
from vector_store import save_data
import time


def index_document(file_path):

    start_time = time.perf_counter()

    print("Processing PDF...")

    chunks = process_document(file_path)

    if not chunks:
        print("No chunks available.")
        return

    print("Total chunks:", len(chunks))

    texts = []

    for chunk in chunks:
        texts.append(chunk["text"])

    print("Generating embeddings...")

    embeddings = generate_embeddings(texts)

    print("Embedding shape:", embeddings.shape)

    save_data(chunks, embeddings)

    end_time = time.perf_counter()

    print("Indexing completed successfully.")

    print(
        "Total time:",
        round(end_time - start_time, 2),
        "seconds"
    )


if __name__ == "__main__":

    file_path = input("Enter PDF file name: ").strip()

    index_document(file_path)