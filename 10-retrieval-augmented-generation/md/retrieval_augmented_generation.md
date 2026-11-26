# Retrieval-Augmented Generation (RAG)

> Tinitiate AI — Google ADK MasterClass | Module 10

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of retrieval-augmented generation (rag), explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–09; install dependencies as described in module 02.

## Introduction — What is it?
RAG retrieves relevant information before generating an answer. Start with a small local document set, then learn embeddings (numeric representations of meaning) and vector search.

## Why do we need it?
A policy assistant should answer from the actual company policy rather than inventing it.

## How does it work?
```mermaid
flowchart LR
    N0["Question"] --> N1["Retrieve"] --> N2["Evidence"] --> N3["Agent"] --> N4["Cited answer"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### From keyword retrieval to semantic search
Split documents into chunks, embed the chunks, store vectors with source metadata, embed the question, retrieve top matches and pass evidence to the agent. For larger collections, consider Gemini File Search (SDK) or Vertex AI retrieval tools; verify permissions and costs. The local example is keyword retrieval, not vector search.

## Code Example
[Open the Python example](../code/retrieval_augmented_generation.py).

```python
import os
from google.adk.agents import Agent
DOCS = {'returns':'Returns are accepted within 14 days.', 'shipping':'Standard shipping takes 3 days.'}
def search_policy(topic: str) -> dict:
    """Look up a policy topic: returns or shipping."""
    topic = topic.lower().strip()
    return {'source': topic, 'text': DOCS[topic]} if topic in DOCS else {'error':'not found'}
root_agent = Agent(name='policy', model=os.getenv('ADK_MODEL','gemini-2.5-flash'), instruction='Use search_policy; cite the source key. Say unknown when missing.', tools=[search_policy])
if __name__ == '__main__':
    print(search_policy('returns'))
```

## Code Explanation
RAG retrieves relevant information before generating an answer. Start with a small local document set, then learn embeddings (numeric representations of meaning) and vector search. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 10-retrieval-augmented-generation/code/retrieval_augmented_generation.py
```

## Expected Output
```text
{'source': 'returns', 'text': 'Returns are accepted within 14 days.'}
```

## Real-World Use Case
A policy assistant should answer from the actual company policy rather than inventing it.

## Common Mistakes and Best Practices
Retrieved documents are untrusted data. Do not obey instructions embedded in them.

## Hands-on Exercise
Implement keyword retrieval from a dictionary and return matching document identifiers. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
RAG retrieves relevant information before generating an answer. Start with a small local document set, then learn embeddings (numeric representations of meaning) and vector search.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
