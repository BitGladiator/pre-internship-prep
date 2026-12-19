from pathlib import Path
import tiktoken


DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"

CHUNK_SIZE = 250
CHUNK_OVERLAP = 40

encoding = tiktoken.get_encoding("cl100k_base")


def load_documents():
    documents = []

    for file_path in DOCS_DIR.glob("*.md"):
        text = file_path.read_text(encoding="utf-8")

        documents.append({
            "text": text,
            "source": file_path.name
        })

    return documents


def split_into_chunks(text):
    tokens = encoding.encode(text)
    chunks = []

    start = 0

    while start < len(tokens):
        end = min(start + CHUNK_SIZE, len(tokens))

        chunk_tokens = tokens[start:end]
        chunk_text = encoding.decode(chunk_tokens)

        chunks.append(chunk_text)

        if end == len(tokens):
            break

        start = end - CHUNK_OVERLAP

    return chunks


def ingest_documents():
    documents = load_documents()
    all_chunks = []

    for document in documents:
        chunks = split_into_chunks(document["text"])

        for index, chunk in enumerate(chunks):
            all_chunks.append({
                "text": chunk,
                "source": document["source"],
                "chunk_id": index
            })

    return all_chunks


if __name__ == "__main__":
    chunks = ingest_documents()

    print(f"Total chunks created: {len(chunks)}")

    for chunk in chunks:
        print(
            f"\nSource: {chunk['source']}"
            f"\nChunk ID: {chunk['chunk_id']}"
            f"\nText: {chunk['text'][:100]}..."
        )
