# Providing Instructions, Knowledge and Tools to Agents
**Technical topic:** Context Engineering

## Learning objective
Give the model relevant instructions, facts and tool descriptions. Files named skills.md, memory.md and tools.md are organizational conventions unless your application explicitly loads them.

## Why do we need it?
Consider this practical task: Load a help desk instruction file explicitly. The concepts below describe the parts of the system involved.

## Terms explained

### skills.md
Optional file describing skills; not automatically loaded by filename.

### memory.md
Optional file containing curated notes; not a memory service.

### tools.md
Optional documentation describing available tools.

### Function docstring
Description attached to a Python function.

### Instructions
Guidance given to the model.

### Memory Bank
Managed long-term memory service.

## Practical example
Load a help desk instruction file explicitly.

## Code and exercises
Continue with the [existing lesson and its code links](context_engineering.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between skills.md and memory.md using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
