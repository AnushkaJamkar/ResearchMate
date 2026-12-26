def chunk_text(text, chunk_size=100, overlap=20):

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    words = text.split()
    chunks = []

    step = chunk_size - overlap

    for start in range(0, len(words), step):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        if end >= len(words):
            break

    return chunks


if __name__ == "__main__":

    sample = (
        "Artificial intelligence helps computers "
        "learn patterns from data and solve complex "
        "real world problems efficiently"
    )

    chunks = chunk_text(sample, chunk_size=5, overlap=2)

    for index, chunk in enumerate(chunks, start=1):
        print(f"Chunk {index}: {chunk}")