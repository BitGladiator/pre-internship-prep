# Pre-Internship Preparation

A place where I'm keeping track of what I've been learning and building before starting my internship.

I started this repository to get more comfortable with programming, understand how software is developed, and explore Generative AI by actually building things instead of just reading about them.

Most of the work here is organised into daily topics, notes, small experiments, and projects. I'll keep updating it as I go.

---

## What I'm learning

I've divided my preparation into three main areas.

| Python Fundamentals | Software Development | Generative AI |
|---|---|---|
| Learning to write better Python code and solve problems. | Understanding how applications are built, tested, and maintained. | Exploring LLMs, embeddings, RAG, and AI-powered applications. |

---

## 01 — Python Fundamentals 

I started with Python because I wanted to get comfortable with the language before moving into more advanced topics.

My focus has been on understanding the basics properly and practising them through code.

**What I've been working on:**
- Variables, data types, and operators
- Conditions and loops
- Functions and modules
- Lists, dictionaries, sets, and tuples
- File handling and exception handling
- Object-oriented programming
- Small coding exercises

**My learning approach:**

<img src="images/learning approach.jpg" width="600"></img>

---

## 02 — Software Development 

After getting familiar with programming, I moved towards understanding how individual pieces of code fit into a working application.

The idea was to learn not only how to write code, but also how developers organise, run, test, and manage it.

**Topics I'm exploring:**
- Understanding application structure
- Working with APIs
- Backend development concepts
- Git and GitHub
- Debugging and testing
- Writing reusable and maintainable code

**How I approach development:**

<img src="images/approach -development.jpg" width="600"></img>

---

## 03 — Generative AI 

This is where I started exploring how Large Language Models work and how they can be used in actual applications.

Rather than stopping at prompt engineering, I wanted to understand the pieces behind an AI application: tokenization, embeddings, retrieval, structured outputs, and tool calling.

**Topics covered:**
- LLM mechanics and tokenization
- Decoding parameters and embeddings
- Prompt engineering
- Structured outputs and guardrails
- RAG architecture and chunking
- Grounded generation and evaluation
- Function calling and agents

**How I approached the topics:**

<img src="images/approach-to-the-topics.png" width="600"></img>

### A project from this section

**Technical Documentation Q&A & Issue Triage Assistant**

I worked on a small application that can answer questions from technical documentation and analyse bug reports.

Some of the things involved in building it:

- Loading Markdown documentation.
- Splitting documents into chunks.
- Generating embeddings using Gemini.
- Storing and retrieving vectors with ChromaDB.
- Generating answers with document references.
- Classifying bug reports using structured output.
- Creating a backend with FastAPI and a UI with Streamlit.

**Basic architecture:**

<img src="images/basic-architecture.png" width="600"></img>

---

## Tools I've used

- Python
- VS Code
- Git and GitHub
- Gemini API
- ChromaDB
- FastAPI
- Streamlit
- Pydantic
- tiktoken

---

## Repository Structure

```text
pre-internship-preparation/
│
├── 01-python-fundamentals/
│
├── 02-software-development/
│
├── 03-generative-ai/
│   └── mini-project/
│
├── notes/
│
└── README.md
```


---

## A few things I've learned along the way

- Understanding a concept is different from being able to implement it.
- Debugging is a big part of learning to code.
- Breaking a large problem into smaller tasks makes it easier to solve.
- AI-generated answers still need to be checked against reliable information.
- Building a small working application teaches things that theory alone cannot.

---

**This repository is a work in progress. More notes, experiments, and projects will be added as I continue learning.**