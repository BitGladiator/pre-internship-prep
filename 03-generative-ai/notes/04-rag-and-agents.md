# RAG Architecture & Chunking

## Objective

Compare retrieval precision using 250-token and 800-token chunks on technical documentation.

## Architecture

Document → Chunking → Gemini Embeddings → Chroma → Query Embedding → Retrieval

## Implementation

- Script: `main.py`
- Embedding model: `gemini-embedding-001`
- Vector database: Chroma
- Token measurement: `tiktoken` (`cl100k_base`)
- Chunk overlap: 40 tokens
- Retrieval: Top 3 results
- Evaluation: Precision@3

## Benchmark Results

| Metric | 250 Tokens | 800 Tokens |
|---|---|---|
| Total chunks | Pending | Pending |
| Indexing time | Pending | Pending |
| Average Precision@3 | Pending | Pending |
| Retrieval time | Pending | Pending |

## Observations

<img src="images/Code-Output-02.jpg" width="600"></img>


