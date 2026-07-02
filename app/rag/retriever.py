from app.rag.chroma_client import get_collection

def query_catalog(query_text: str, limit: int = 5):
    collection = get_collection()
    
    results = collection.query(
        query_texts=[query_text],
        n_results=limit
    )
    
    docs = []
    if results and 'documents' in results and results['documents']:
        for i in range(len(results['documents'][0])):
            docs.append({
                "text": results['documents'][0][i],
                "metadata": results['metadatas'][0][i]
            })
    return docs