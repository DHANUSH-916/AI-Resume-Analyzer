from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')


def generate_embeddings(chunks):

    embeddings = model.encode(chunks)

    return embeddings


def generate_query_embedding(text):

    embedding = model.encode(text)

    return embedding