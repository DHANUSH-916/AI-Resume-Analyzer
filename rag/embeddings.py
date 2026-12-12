import os
import numpy as np
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# Read Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-embedding-001"
EMBEDDING_DIMENSIONS = 768


def generate_embeddings(chunks):
    """Generate embeddings for resume text chunks."""

    if not chunks:
        return np.array([])

    result = client.models.embed_content(
        model=MODEL_NAME,
        contents=chunks,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT",
            output_dimensionality=EMBEDDING_DIMENSIONS
        )
    )

    embeddings = [
        embedding.values
        for embedding in result.embeddings
    ]

    return np.array(embeddings, dtype=np.float32)


def generate_query_embedding(text):
    """Generate an embedding for the job description."""

    result = client.models.embed_content(
        model=MODEL_NAME,
        contents=text,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=EMBEDDING_DIMENSIONS
        )
    )

    embedding = result.embeddings[0].values

    return np.array(embedding, dtype=np.float32)