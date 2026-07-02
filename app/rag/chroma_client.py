from chromadb import PersistentClient
from chromadb.api.models.Collection import Collection

from app.config import (
    CHROMA_DB_PATH,
    COLLECTION_NAME,
)

# Initialize the persistent client once
client = PersistentClient(path=CHROMA_DB_PATH)


def get_collection() -> Collection:
    """
    Return the SHL collection.
    Create it if it does not already exist.
    """

    try:
        collection = client.get_collection(COLLECTION_NAME)

    except Exception:

        collection = client.create_collection(
            name=COLLECTION_NAME,
            metadata={
                "description": "SHL Individual Test Solutions"
            },
        )

    return collection


def collection_exists() -> bool:
    """
    Check whether the collection already exists.
    """

    collections = client.list_collections()

    return any(
        c.name == COLLECTION_NAME
        for c in collections
    )


def delete_collection() -> None:
    """
    Delete the collection.
    Useful while rebuilding the vector database.
    """

    if collection_exists():
        client.delete_collection(COLLECTION_NAME)


def reset_collection() -> Collection:
    """
    Delete and recreate the collection.
    """

    delete_collection()

    return get_collection()


def count_documents() -> int:
    """
    Return number of indexed documents.
    """

    collection = get_collection()

    return collection.count()


def peek(limit: int = 5):
    """
    Return a few indexed records for debugging.
    """

    collection = get_collection()

    return collection.peek(limit=limit)