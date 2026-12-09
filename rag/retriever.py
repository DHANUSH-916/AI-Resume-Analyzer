from rag.vector_store import collection
from rag.embeddings import generate_query_embedding


def retrieve_relevant_chunks(job_description, top_k=3):

    # Convert job description into embedding
    query_embedding = generate_query_embedding(job_description)

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=top_k
    )

    # Extract matching resume chunks
    retrieved_chunks = results["documents"][0]

    return retrieved_chunks