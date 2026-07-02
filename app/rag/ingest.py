import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.rag.chroma_client import (
    reset_collection,
    get_collection,
)

from app.rag.embeddings import (
    build_document_text,
    embed_documents,
)

CATALOG_PATH = PROJECT_ROOT / "data" / "catalog.json"


def load_catalog():
    """
    Load the SHL catalog JSON.
    """

    if not CATALOG_PATH.exists():
        raise FileNotFoundError(
            f"Catalog not found: {CATALOG_PATH}"
        )

    with open(CATALOG_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def prepare_documents(catalog):
    """
    Convert catalog entries into
    ids, documents and metadata.
    """

    ids = []
    docs = []
    metadata = []

    for index, item in enumerate(catalog):

        ids.append(str(index))

        docs.append(
            build_document_text(item)
        )

        metadata.append(
            {
                "name": item.get("name", ""),
                "url": item.get("url", ""),
                "test_type": item.get("test_type", ""),
                "description": item.get(
                    "description",
                    "",
                ),
            }
        )

    return ids, docs, metadata


def ingest():

    print("=" * 60)
    print("Loading SHL catalog...")
    print("=" * 60)

    catalog = load_catalog()

    print(f"Loaded {len(catalog)} assessments.")

    print()

    ids, docs, metadata = prepare_documents(catalog)

    print("Generating embeddings...")

    embeddings = embed_documents(docs)

    print()

    print("Resetting ChromaDB collection...")

    collection = reset_collection()

    print("Adding documents...")

    collection.add(
        ids=ids,
        documents=docs,
        embeddings=embeddings,
        metadatas=metadata,
    )

    print()

    print("=" * 60)
    print("Indexing Complete")
    print("=" * 60)

    print(f"Documents Indexed : {collection.count()}")

    print("=" * 60)


def verify():

    collection = get_collection()

    print()

    print("=" * 60)
    print("Collection Statistics")
    print("=" * 60)

    print("Documents:", collection.count())

    sample = collection.peek(limit=3)

    print()

    print("Sample Records")

    print(sample)


if __name__ == "__main__":

    ingest()

    verify()