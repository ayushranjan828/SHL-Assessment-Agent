# SHL Assessment Recommendation Agent

A web-based assistant for recommending SHL assessment solutions based on user queries. The app uses FastAPI for the backend, a simple chat-style frontend, and a retrieval layer to suggest relevant assessments from a local catalog.

## What this project does

This application helps users:

- describe a hiring or role requirement in natural language
- receive assessment recommendations
- compare assessment options
- ask follow-up questions through a chat-style interface

## Main features

- FastAPI backend with REST API routes
- Responsive chat UI served from the app itself
- Retrieval from a local SHL catalog and ChromaDB
- Handling for clarification and comparison requests
- Basic prompt-injection protection
- Automated tests with pytest

## Project structure

```text
app/                # main FastAPI application package
├── agent/          # conversation planning and decision logic
├── api/            # FastAPI routes
├── rag/            # retrieval and vector database logic
├── scraper/        # catalog scraping utilities
├── services/       # service integrations
├── static/         # CSS and JavaScript for the frontend
├── templates/      # HTML frontend files
├── config.py       # environment configuration
├── main.py         # FastAPI entrypoint
└── models.py       # request and response models

data/               # local catalog and conversation data
chroma_db/          # Chroma vector database storage
tests/              # automated tests
scripts/            # helper scripts for running the app and tests
docs/               # documentation files
```

## Requirements

- Python 3.10+
- Windows PowerShell or another terminal
- Virtual environment recommended

## Setup

1. Clone the repository

```powershell
git clone <repository-url>
cd E:\Assingment\SHL Assessment Agent
```

2. Create and activate a virtual environment

```powershell
python -m venv myenv
myenv\Scripts\Activate.ps1
```

3. Install dependencies

```powershell
pip install -r requirements.txt
```

4. Create a `.env` file if required

```text
MISTRAL_API_KEY=your_key_here
COLLECTION_NAME=shl_catalog
CHROMA_DB_PATH=./chroma_db
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
TOP_K=8
MISTRAL_MODEL=mistral-small-latest
```

## Run the app

Start the backend from the project root:

```powershell
cd E:\Assingment\SHL Assessment Agent
myenv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

You can also use the helper script:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_server.ps1
```

Open the app in your browser:

```text
http://127.0.0.1:8000/
```

API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## API endpoints

### Health check

```http
GET /health
```

Response:

```json
{
  "status": "ok"
}
```

### Chat

```http
POST /chat
```

Example request:

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hiring a Java developer"
    }
  ]
}
```

Example response:

```json
{
  "reply": "Searching the SHL catalog...",
  "recommendations": [],
  "end_of_conversation": false
}
```

## Optional data setup

To rebuild the local catalog data:

```powershell
python -m app.scraper.scrape
python -m app.rag.ingest
```

## Testing

Run the test suite:

```powershell
myenv\Scripts\python -m pytest -q
```
Or use:

```powershell
powershell -ExecutionPolicy Bypass -File .\\scripts\\run_tests.ps1
```
## Docker

Build the image:

```powershell
docker build -t shl-agent .
```

Run the container:

```powershell
docker run -p 8000:8000 shl-agent
```

## Technologies used

- FastAPI
- Uvicorn
- Pydantic
- ChromaDB
- Sentence Transformers
- BeautifulSoup
- Pytest