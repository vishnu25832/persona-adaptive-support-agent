import os
from dotenv import load_dotenv

import chromadb
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

chroma_client = chromadb.PersistentClient(path="./chroma_db")

collection = chroma_client.get_or_create_collection(
    name="support_docs"
)


def get_embedding(text):

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )

    return response.embeddings[0].values


def ingest_document(filepath):

    filename = os.path.basename(filepath)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    embedding = get_embedding(content)

    collection.add(
        ids=[filename],
        documents=[content],
        embeddings=[embedding],
        metadatas=[{"source": filename}]
    )

    print(f"Added: {filename}")
    
def retrieve(query, top_k=2):

    query_embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results["documents"][0]