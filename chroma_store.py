
import chromadb


def get_collection():

    client = chromadb.PersistentClient(
        path="chroma_db"
    )

    collection = client.get_or_create_collection(
        name="research_documents_cosine",
        metadata={"hnsw:space": "cosine"}
    )

    return collection
