# Teaching Agents to Find Answers in Documents
**Technical topic:** Retrieval-Augmented Generation (RAG)

## Learning objective
Find relevant document passages before generating an answer. Explore managed file search and cloud retrieval. Web search grounding is a separate way to find current public information.

## Why do we need it?
Consider this practical task: Answer a question using a local refund policy. The concepts below describe the parts of the system involved.

## Terms explained

### RAG
Retrieval-augmented generation: retrieve relevant evidence before answering.

### Embedding
Numeric representation used for similarity search.

### Vector database
Stores and searches vectors.

### file_search_stores
Managed containers for searchable files.

### types.FileSearch
SDK configuration for managed file retrieval.

### Vertex AI RAG Engine
Managed cloud retrieval service.

### Vertex AI Search
Cloud search service for indexed information.

### Google Search grounding
Uses web search evidence instead of a private document store.

## Practical example
Answer a question using a local refund policy.

## Code and exercises
Continue with the [existing lesson and its code links](retrieval_augmented_generation.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between RAG and Embedding using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
