import os
import time
from pathlib import Path

import chromadb
import tiktoken

from dotenv import load_dotenv
from google import genai
from google.genai import types



load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)

EMBEDDING_MODEL = "gemini-embedding-001"

encoding = tiktoken.get_encoding("cl100k_base")

DATA_DIR = Path("docs")
DB_DIR = "./chroma_db"


def load_documents():
    documents = []

    for path in DATA_DIR.glob("*.md"):
        text = path.read_text(encoding="utf-8")

        documents.append({
            "source": path.name,
            "text": text,
        })

    if not documents:
        raise ValueError("No Markdown files found inside docs/")

    return documents


def count_tokens(text):
    return len(encoding.encode(text))


def create_chunks(text, chunk_size, overlap=40):
    tokens = encoding.encode(text)
    chunks = []

    start = 0

    while start < len(tokens):
        end = min(start + chunk_size, len(tokens))

        chunk_tokens = tokens[start:end]
        chunk_text = encoding.decode(chunk_tokens)

        chunks.append(chunk_text)

        if end == len(tokens):
            break

        start = end - overlap

    return chunks



def create_embedding(text, task_type):
    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type,
        ),
    )

    return response.embeddings[0].values



def build_collection(documents, chunk_size):
    db = chromadb.PersistentClient(path=DB_DIR)

    collection_name = f"technical_docs_{chunk_size}"

    try:
        db.delete_collection(collection_name)
    except Exception:
        pass

    collection = db.create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"},
    )

    ids = []
    texts = []
    metadatas = []
    embeddings = []

    chunk_number = 0

    for document in documents:
        chunks = create_chunks(
            document["text"],
            chunk_size=chunk_size,
            overlap=40,
        )

        for chunk in chunks:
            vector = create_embedding(
                chunk,
                "RETRIEVAL_DOCUMENT",
            )

            ids.append(f"chunk-{chunk_number}")
            texts.append(chunk)

            metadatas.append({
                "source": document["source"],
                "chunk_size": chunk_size,
            })

            embeddings.append(vector)

            chunk_number += 1

    collection.add(
        ids=ids,
        documents=texts,
        metadatas=metadatas,
        embeddings=embeddings,
    )

    return collection, len(texts)



def evaluate(collection, questions):
    precision_scores = []

    for question in questions:
        query_vector = create_embedding(
            question["query"],
            "RETRIEVAL_QUERY",
        )

        results = collection.query(
            query_embeddings=[query_vector],
            n_results=3,
        )

        retrieved_sources = results["metadatas"][0]

        relevant = sum(
            1
            for item in retrieved_sources
            if item["source"] == question["expected_source"]
        )

        precision = relevant / len(retrieved_sources)

        precision_scores.append(precision)

        print("\nQuestion:", question["query"])
        print("Expected source:", question["expected_source"])
        print("Retrieved sources:", [
            item["source"] for item in retrieved_sources
        ])
        print("Precision@3:", round(precision, 2))

    average = sum(precision_scores) / len(precision_scores)

    return average



if __name__ == "__main__":

    documents = load_documents()

    questions = [
        {
            "query": "How does the application refresh an expired access token?",
            "expected_source": "authentication.md",
        },
        {
            "query": "How can connection pooling reduce database overhead?",
            "expected_source": "database.md",
        },
        {
            "query": "How should a failed application deployment be rolled back?",
            "expected_source": "deployment.md",
        },
    ]

    print("Loaded documents:", len(documents))

    for chunk_size in [250, 800]:

        print(f"\n===== CHUNK SIZE: {chunk_size} =====")

        start_time = time.perf_counter()

        collection, total_chunks = build_collection(
            documents,
            chunk_size,
        )

        indexing_time = time.perf_counter() - start_time

        print("Total chunks:", total_chunks)
        print("Indexing time:", round(indexing_time, 2), "seconds")

        retrieval_start = time.perf_counter()

        average_precision = evaluate(
            collection,
            questions,
        )

        retrieval_time = time.perf_counter() - retrieval_start

        print("\nAverage Precision@3:",
              round(average_precision, 2))

        print("Retrieval time:",
              round(retrieval_time, 2), "seconds")
