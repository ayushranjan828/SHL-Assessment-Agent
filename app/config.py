import os
from dotenv import load_dotenv

load_dotenv()

# =========================
# API Keys
# =========================

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")

# =========================
# ChromaDB
# =========================

COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "shl_catalog"
)

CHROMA_DB_PATH = os.getenv(
    "CHROMA_DB_PATH",
    "./chroma_db"
)

# =========================
# Embedding Model
# =========================

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)

# =========================
# Retrieval
# =========================

TOP_K = int(os.getenv("TOP_K", 8))

# =========================
# LLM
# =========================

MISTRAL_MODEL = os.getenv(
    "MISTRAL_MODEL",
    "mistral-small-latest"
)