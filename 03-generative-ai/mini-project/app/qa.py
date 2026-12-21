from google.genai import types

from app.retrieval import (
    client,
    search_documents,
)


MODEL = "gemini-helium"


def answer_question(question):
    results = search_documents(question, top_k=3)
    distances = results.get("distances", [[]])[0]
    if not distances or min(distances) > 0.55:
      return {
        "answer": "I could not find sufficiently relevant information in the documents.",
        "sources": []
      }
    
    if not results["documents"] or not results["documents"][0]:
        return {
            "answer": "I could not find relevant information in the documents.",
            "sources": []
        }
    context_parts = []
    sources = []

    for index, text in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][index]

        source = metadata["source"]
        chunk_id = metadata["chunk_id"]

        context_parts.append(
            f"[Source: {source}, Chunk: {chunk_id}]\n{text}"
        )

        sources.append({
            "source": source,
            "chunk_id": chunk_id
        })

    context = "\n\n".join(context_parts)
    prompt = f"""
      You are a technical documentation assistant.
      
      Answer the user's question using ONLY the context below.
      
      Rules:
      1. Do not invent technical information.
      2. If the context does not contain the answer, say so.
      3. Cite the source filename for each important claim.
      4. Keep the answer clear and concise.

      DOCUMENT CONTEXT:
      {context}
      
      USER QUESTION:
      {question}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.0,
            max_output_tokens=500
        )
    )


    return {
        "answer": response.text or "No answer was generated.",
        "sources": sources
    }


if __name__ == "__main__":
    question = "How long is an access token valid?"

    result = answer_question(question)

    print("\nQUESTION:")
    print(question)

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    for source in result["sources"]:
        print(
            f"- {source['source']} "
            f"(chunk {source['chunk_id']})"
        )
