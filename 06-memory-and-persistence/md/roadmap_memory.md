# How Agents Remember Information
**Technical topic:** Memory & Persistence

## Learning objective
Save conversations in memory or a database. Retrieve useful facts across conversations with a memory service. Saving a session is different from retrieving long-term memories.

## Why do we need it?
Consider this practical task: Remember a returning customer’s preferred language. The concepts below describe the parts of the system involved.

## Terms explained

### SessionService
Interface for conversation storage.

### InMemorySessionService
Keeps sessions in process memory.

### DatabaseSessionService
Stores sessions in a database.

### VertexAiSessionService
Cloud-backed session implementation in the pinned API.

### MemoryService
Interface for storing and searching memories.

### VertexAiMemoryBankService
Cloud-backed memory integration.

### load_memory
Tool that retrieves relevant memories.

## Practical example
Remember a returning customer’s preferred language.

## Code and exercises
Continue with the [existing lesson and its code links](memory_and_persistence.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between SessionService and InMemorySessionService using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
