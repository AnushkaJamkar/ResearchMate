
from pdf_reader import validate_pdf, extract_pdf_text
from text_chunker import chunk_text


def process_document(file_path, chunk_size=100, overlap=20):

    if not validate_pdf(file_path):
        print("Invalid PDF file.")
        return []

    pages = extract_pdf_text(file_path)

    all_chunks = []
    chunk_id = 1

    for page in pages:

        if page["status"] != "success":
            continue

        page_chunks = chunk_text(
            page["text"],
            chunk_size,
            overlap
        )

        for chunk in page_chunks:

            all_chunks.append({
                "chunk_id": chunk_id,
                "page_number": page["page_number"],
                "text": chunk
            })

            chunk_id += 1

    return all_chunks


if __name__ == "__main__":

    file_path = input("Enter PDF file name: ").strip()

    chunks = process_document(file_path)

    print("Total chunks generated:", len(chunks))

    for chunk in chunks[:3]:

        print("\nChunk ID:", chunk["chunk_id"])
        print("Page Number:", chunk["page_number"])
        print("Text:", chunk["text"])
