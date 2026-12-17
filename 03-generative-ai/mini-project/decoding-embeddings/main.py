import os
import math
from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

client = genai.Client(api_key=api_key)

GENERATION_MODEL = "gemini-3.6-flash"
EMBEDDING_MODEL = "gemini-embedding-001"




def test_temperature():

    prompt = "Explain Python programming in two sentences."

    temperatures = [0.0, 0.5, 1.0]

    print("\nTEMPERATURE EXPERIMENT")

    for temperature in temperatures:

        print(f"\nTemperature: {temperature}")

        for attempt in range(3):

            response = client.models.generate_content(
                model=GENERATION_MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                    top_p=0.95,
                    max_output_tokens=100
                )
            )

            print(f"Attempt {attempt + 1}:")
            print(response.text)




def cosine_siilarity(vector_a, vector_b):

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(
        sum(a * a for a in vector_a)
    )

    magnitude_b = math.sqrt(
        sum(b * b for b in vector_b)
    )

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)




def test_embeddings():

    documents = [
        "Python is a popular programming language.",
        "I enjoy writing software and developing applications.",
        "The weather is cold and rainy today."
    ]

    query = "I want to learn software development."

    print("\nEMBEDDING EXPERIMENT")


    document_response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=documents,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT"
        )
    )

    document_vectors = [
        embedding.values
        for embedding in document_response.embeddings
    ]


    query_response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=query,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY"
        )
    )

    query_vector = query_response.embeddings[0].values


    for index, document_vector in enumerate(document_vectors):

        score = cosine_similarity(
            query_vector,
            document_vector
        )

        print(f"\nDocument {index + 1}: {documents[index]}")
        print(f"Similarity: {score:.4f}")




def keyword_search():

    documents = [
        "Python is a popular programming language.",
        "I enjoy writing software and developing applications.",
        "The weather is cold and rainy today."
    ]

    query = "software development"

    print("\nKEYWORD SEARCH")

    for document in documents:

        matches = sum(
            word.lower() in document.lower()
            for word in query.split()
        )

        print(f"{matches} keyword matches: {document}")


if __name__ == "__main__":

    test_temperature()
    test_embeddings()
    keyword_search()
