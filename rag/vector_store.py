import chromadb
import uuid
import os

# Create persistent ChromaDB client
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "chroma_db")

client = chromadb.PersistentClient(path=DB_PATH)

# New collection for Gemini embeddings (768 dimensions)
collection = client.get_or_create_collection(
    name="resume_collection_gemini"
)


def store_embeddings(chunks, embeddings, resume_id):

    if not chunks:
        return 0

    ids = []
    metadata = []

    for i, chunk in enumerate(chunks):

        ids.append(str(uuid.uuid4()))

        metadata.append({
            "chunk_number": i + 1,
            "resume_id": resume_id
        })

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadata
    )

    return len(chunks)