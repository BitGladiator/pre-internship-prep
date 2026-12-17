# Decoding Parameters & Embeddings

## 1. Topics Covered

- **Temperature:** Controls randomness and variation in generated responses.
- **Top-p:** Controls token selection using cumulative probability.
- **Max Output Tokens:** Limits the maximum number of tokens generated.
- **Embeddings:** Numerical representations of text.
- **Dense Vectors:** Vectors containing numerical values representing text information.
- **Cosine Similarity:** Measures the similarity between two vectors.
- **Semantic Search:** Finds information based on meaning rather than exact keywords.

## 2. Decoding Parameters

| Parameter | Purpose |
|---|---|
| Temperature | Controls response randomness |
| Top-p | Restricts token selection based on cumulative probability |
| Max Output Tokens | Limits response length |

### Temperature Experiment

Tested three temperature values:

- 0.0 – More predictable responses.
- 0.5 – Moderate variation.
- 1.0 – More response variation.

Each temperature was tested with three API requests.


## 3. Embeddings

Embeddings convert text into numerical vectors.

Example:

```python
document = "Python is a programming language"

vector = [0.21, -0.45, 0.78, 0.12]
```

The vector above is illustrative.

### Important Concepts

- Embeddings represent the meaning of text numerically.
- Similar meanings tend to have closer representations.
- Gemini's `gemini-embedding-001` model supports up to 3072 dimensions.
- Embeddings are useful for semantic search and RAG applications.

## 4. Cosine Similarity

Cosine similarity measures the angle between two vectors.

Formula:

\[
\text{Similarity}(A,B)=
\frac{A\cdot B}{\|A\|\|B\|}
\]

General interpretation:

| Score | Interpretation |
|---|---|
| Close to 1 | Similar direction |
| Close to 0 | Little directional similarity |
| Close to -1 | Opposite direction |

Implemented a Python function using:
- Dot product.
- Vector magnitude.
- Cosine similarity formula.

## 5. Keyword Search vs Semantic Search

| Keyword Search | Semantic Search |
|---|---|
| Matches exact words | Matches meaning |
| Does not require embeddings | Requires embeddings |
| Can miss synonyms | Can identify related concepts |


Implemented four components:

1. `test_temperature()` – Tests generation at different temperature values.
2. `cosine_similarity()` – Calculates similarity between two vectors.
3. `test_embeddings()` – Generates Gemini embeddings and compares documents with a query.
4. `keyword_search()` – Performs basic keyword matching.

### Technologies Used

- Python
- Google Gen AI SDK (`google-genai`)
- Gemini API
- `python-dotenv`
- Python `math` module


## 6. Complexity Analysis

Let:
- n = number of documents.
- d = number of embedding dimensions.

| Operation | Time Complexity |
|---|---|
| Cosine similarity | O(d) |
| Compare query with n documents | O(nd) |
| Keyword search | Depends on document and query length |
| Store document embeddings | O(nd) space |



## 7. Key Learnings

- Temperature influences response variation.
- Top-p controls the candidate token pool.
- Max output tokens limits generated response length.
- Embeddings represent text as numerical vectors.
- Cosine similarity compares vector directions.
- Semantic search finds related information based on meaning.
- Embeddings are a foundation of Retrieval-Augmented Generation (RAG).

