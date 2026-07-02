from functools import lru_cache
from typing import List

from sentence_transformers import SentenceTransformer

from app.config import EMBEDDING_MODEL


@lru_cache(maxsize=1)
def get_embedding_model() -> SentenceTransformer:
    """
    Load the embedding model only once.

    lru_cache prevents reloading the model
    for every API request.
    """
    return SentenceTransformer(EMBEDDING_MODEL)


def embed_text(text: str) -> List[float]:
    """
    Generate embedding for a single string.
    """

    if not text or not text.strip():
        raise ValueError("Input text cannot be empty.")

    model = get_embedding_model()

    embedding = model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding.tolist()


def embed_documents(documents: List[str]) -> List[List[float]]:
    """
    Generate embeddings for multiple documents.
    """

    if not documents:
        return []

    model = get_embedding_model()

    embeddings = model.encode(
        documents,
        normalize_embeddings=True,
        show_progress_bar=True,
        batch_size=32,
    )

    return embeddings.tolist()


def build_document_text(document: dict) -> str:
    """
    Convert one SHL assessment into searchable text.

    This text is what gets embedded and stored in ChromaDB.
    """

    fields = [
        document.get("name", ""),
        document.get("description", ""),
        document.get("job_levels", ""),
        document.get("languages", ""),
        document.get("assessment_length", ""),
        document.get("test_type", ""),
        " ".join(document.get("skills", [])),
        " ".join(document.get("categories", [])),
    ]

    return "\n".join(
        value.strip()
        for value in fields
        if value
    )


def build_documents(catalog: List[dict]) -> List[str]:
    """
    Build searchable text for the entire catalog.
    """

    return [
        build_document_text(item)
        for item in catalog
    ]