import os
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.ingestion import ingest_documents


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=API_KEY)


DB_DIR = Path(__file__).resolve().parent.parent / "chroma_db"

chroma_client = chromadb.PersistentClient(
    path=str(DB_DIR)
)

collection = chroma_client.get_or_create_collection(
    name="technical_docs",
    metadata={"hnsw:space": "cosine"}
)


def create_embedding(text, task_type):
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type
        )
    )

    return response.embeddings[0].values


def build_vector_database():
    chunks = ingest_documents()

    if not chunks:
        print("No documents found.")
        return

    ids = []
    texts = []
    metadatas = []
    embeddings = []

    for index, chunk in enumerate(chunks):
        vector = create_embedding(
            chunk["text"],
            "RETRIEVAL_DOCUMENT"
        )

        ids.append(
            f"{chunk['source']}_{chunk['chunk_id']}"
        )

        texts.append(chunk["text"])

        metadatas.append({
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"]
        })

        embeddings.append(vector)

    collection.upsert(
        ids=ids,
        documents=texts,
        metadatas=metadatas,
        embeddings=embeddings
    )

    print(f"Stored {len(chunks)} chunks in ChromaDB.")


def search_documents(question, top_k=3):
    query_embedding = create_embedding(
        question,
        "RETRIEVAL_QUERY"
    )

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count())
    )

    return results


if __name__ == "__main__":
    build_vector_database()

    question = "How long is an access token valid?"

    results = search_documents(question)

    print("\nSearch results:")

    for index, text in enumerate(results["documents"][0]):
        source = results["metadatas"][0][index]["source"]
        distance = results["distances"][0][index]

        print(f"\nResult {index + 1}")
        print(f"Source: {source}")
        print(f"Distance: {distance:.4f}")
        print(f"Text: {text[:200]}")
