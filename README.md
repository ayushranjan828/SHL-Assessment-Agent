# SHL Assessment Recommendation Agent

A Retrieval-Augmented Generation (RAG) conversational agent that recommends SHL Individual Test Solutions using FastAPI, ChromaDB, Sentence Transformers, and the Mistral API.

---

## Features

- FastAPI REST API
- ChromaDB Vector Database
- SentenceTransformer Embeddings
- Mistral API Integration
- SHL Catalog Scraper
- Recommendation Engine
- Assessment Comparison
- Clarification Questions
- Prompt Injection Protection
- Unit Tests
- Docker Support

---

## Project Structure

```text
app/
│
├── agent/
├── api/
├── rag/
├── scraper/
├── services/
├── models.py
├── config.py
└── main.py
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>

cd shl-assessment-agent
```

Create virtual environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env`

```text
MISTRAL_API_KEY=YOUR_API_KEY

COLLECTION_NAME=shl_catalog

CHROMA_DB_PATH=./chroma_db

EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

TOP_K=8

MISTRAL_MODEL=mistral-small-latest
```

---

## Scrape SHL Catalog

```bash
python -m app.scraper.scrape
```

Creates

```
data/catalog.json
```

---

## Build ChromaDB

```bash
python -m app.rag.ingest
```

---

## Run API

```bash
uvicorn app.main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

## Endpoints

### GET /health

Returns

```json
{
    "status":"ok"
}
```

---

### POST /chat

Request

```json
{
    "messages":[
        {
            "role":"user",
            "content":"Hiring Java Developer"
        }
    ]
}
```

Response

```json
{
    "reply":"Here are suitable SHL assessments.",

    "recommendations":[
        {
            "name":"Java 8 (New)",
            "url":"https://www.shl.com/...",

            "test_type":"Knowledge"
        }
    ],

    "end_of_conversation":false
}
```

---

## Run Tests

```bash
pytest
```

---

## Docker

Build

```bash
docker build -t shl-agent .
```

Run

```bash
docker run -p 8000:8000 shl-agent
```

---

## Tech Stack

- FastAPI
- ChromaDB
- Sentence Transformers
- Mistral API
- BeautifulSoup
- Pytest
- Docker

---

## Future Improvements

- Cross-Encoder reranking
- Playwright scraper
- Redis caching
- Conversation analytics
- Hybrid BM25 + Vector Search
- Streaming responses
- LangGraph workflow