from rag.vector_store import collection
from rag.embeddings import generate_query_embedding


def retrieve_relevant_chunks(job_description, resume_id, top_k=3):

    query_embedding = generate_query_embedding(job_description)

    # Check how many chunks belong to this resume
    result = collection.get(
        where={"resume_id": resume_id}
    )

    total_chunks = len(result["ids"])

    if total_chunks == 0:
        return []

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=min(top_k, total_chunks),
        where={"resume_id": resume_id}
    )

    retrieved_chunks = results["documents"][0]

    return retrieved_chunks