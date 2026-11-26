# Context Engineering

> Tinitiate AI — Google ADK MasterClass | Module 12

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of context engineering, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–11; install dependencies as described in module 02.

## Introduction — What is it?
Context is the information the model receives: instructions, conversation, relevant documents and tool descriptions. Context engineering means selecting the right information rather than sending everything.

## Why do we need it?
Long conversations and unnecessary documents increase cost and can distract the model.

## How does it work?
```mermaid
flowchart LR
    N0["Request"] --> N1["Select relevant context"] --> N2["Agent"] --> N3["Answer"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Context caching
Caching may reduce repeated processing of stable prefixes for supported models. It is distinct from session memory and must be configured explicitly. Store only necessary preferences, trim irrelevant history, and separate trusted system instructions from retrieved content.

## Code Example
[Open the Python example](../code/context_engineering.py).

```python
from pathlib import Path
base = Path(__file__).resolve().parent.parent / 'context'
def build_instruction():
    return '\n'.join((base / name).read_text(encoding='utf-8') for name in ('skills.md','memory.md','tools.md'))
if __name__ == '__main__':
    print(build_instruction())
```

## Code Explanation
Context is the information the model receives: instructions, conversation, relevant documents and tool descriptions. Context engineering means selecting the right information rather than sending everything. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Runs locally without a model API call.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 12-context-engineering/code/context_engineering.py
```

## Expected Output
```text
Three short instruction sections from skills.md, memory.md and tools.md.
```

## Real-World Use Case
Long conversations and unnecessary documents increase cost and can distract the model.

## Common Mistakes and Best Practices
These markdown names are a course convention, not automatically loaded ADK files. Do not load untrusted instructions.

## Hands-on Exercise
Keep only the last two conversation turns. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
Context is the information the model receives: instructions, conversation, relevant documents and tool descriptions. Context engineering means selecting the right information rather than sending everything.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
