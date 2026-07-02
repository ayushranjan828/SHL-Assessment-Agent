import json
import re
from pathlib import Path
from typing import Any, Dict, List

from app.rag.chroma_client import get_collection

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CATALOG_PATH = PROJECT_ROOT / "data" / "catalog.json"


def query_catalog(query_text: str, limit: int = 5):
    collection = get_collection()

    results = collection.query(
        query_texts=[query_text],
        n_results=limit,
    )

    docs = []
    if results and "documents" in results and results["documents"]:
        for i in range(len(results["documents"][0])):
            docs.append({
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
            })
    return docs


def _load_catalog() -> List[Dict[str, Any]]:
    with open(CATALOG_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def _normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def _build_search_text(item: Dict[str, Any]) -> str:
    parts = [
        item.get("name", ""),
        item.get("description", ""),
        item.get("test_type", ""),
        " ".join(item.get("skills", [])),
        " ".join(item.get("categories", [])),
        item.get("job_levels", ""),
        item.get("languages", ""),
    ]
    return " ".join(part for part in parts if part)


def retrieve_assessments(query_text: str, top_k: int = 5) -> List[Dict[str, Any]]:
    """
    Return assessment recommendations for a user query.

    The function first tries the Chroma-backed query path when available,
    then falls back to a lightweight keyword-based search over the local
    catalog so the API remains usable in tests and development.
    """

    query = (query_text or "").strip()
    catalog = _load_catalog()

    if not catalog:
        return []

    vector_results = query_catalog(query, limit=max(top_k, 5))
    if vector_results:
        results = []
        for entry in vector_results:
            metadata = entry.get("metadata") or {}
            if metadata:
                results.append({
                    "name": metadata.get("name", ""),
                    "url": metadata.get("url", ""),
                    "test_type": metadata.get("test_type", ""),
                })
        if results:
            return results[:top_k]

    query_terms = [term for term in _normalize(query).split() if term]

    scored = []
    for item in catalog:
        search_text = _build_search_text(item)
        search_text_norm = _normalize(search_text)

        score = 0
        if not query_terms:
            score = 0
        else:
            for term in query_terms:
                if term in search_text_norm:
                    score += 2
                if term in _normalize(item.get("name", "")):
                    score += 3

        scored.append((score, item))

    scored.sort(key=lambda item: item[0], reverse=True)

    if not query_terms:
        ranked = catalog[:top_k]
    else:
        ranked = [item for _, item in scored if _] if False else []
        ranked = [item for _, item in scored if item is not None]

    results = []
    for item in ranked[:top_k]:
        results.append({
            "name": item.get("name", ""),
            "url": item.get("url", ""),
            "test_type": item.get("test_type", ""),
        })

    return results