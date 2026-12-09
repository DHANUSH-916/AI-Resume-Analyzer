import chromadb
import uuid

# Create persistent ChromaDB client
client = chromadb.PersistentClient(path="chroma_db")

# Create or access collection
collection = client.get_or_create_collection(
    name="resume_collection"
)


def store_embeddings(chunks, embeddings):

    ids = []
    metadata = []

    for i, chunk in enumerate(chunks):

        ids.append(str(uuid.uuid4()))

        metadata.append({
            "chunk_number": i + 1
        })

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadata
    )

    return collection.count()