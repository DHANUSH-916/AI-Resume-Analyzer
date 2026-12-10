import chromadb
import uuid

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="resume_collection"
)


def store_embeddings(chunks, embeddings, resume_id):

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