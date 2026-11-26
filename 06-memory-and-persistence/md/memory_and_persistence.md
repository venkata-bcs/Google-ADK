# Memory and Persistence

> Tinitiate AI — Google ADK MasterClass | Module 06

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of memory and persistence, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–05; install dependencies as described in module 02.

## Introduction — What is it?
Session history describes the present conversation; memory makes useful information retrievable later. Persistence keeps data after the process exits. Artifacts store file-like content separately from ordinary state.

## Why do we need it?
A returning learner may want to resume after closing the program.

## How does it work?
```mermaid
flowchart LR
    N0["Conversation"] --> N1["Session store"] --> N2["Restart"] --> N3["Retrieve"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Memory and artifacts
ADK memory services can ingest prior sessions and search relevant memories; use a persistent service when needed. Artifact services store versioned binary or text files (for example a generated PDF). Keep only artifact identifiers in ordinary state. Apply retention rules and avoid saving private details by default.

## Code Example
[Open the Python example](../code/memory_and_persistence.py).

```python
import asyncio
from pathlib import Path
from google.adk.sessions import DatabaseSessionService

async def main():
    db = Path('training_sessions.db').resolve()
    service = DatabaseSessionService(db_url=f'sqlite+aiosqlite:///{db.as_posix()}')
    session = await service.create_session(app_name='course', user_id='u1', state={'topic':'tools'})
    saved = await service.get_session(app_name='course', user_id='u1', session_id=session.id)
    print(saved.state['topic'])

if __name__ == '__main__':
    asyncio.run(main())
```

## Code Explanation
Session history describes the present conversation; memory makes useful information retrievable later. Persistence keeps data after the process exits. Artifacts store file-like content separately from ordinary state. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 06-memory-and-persistence/code/memory_and_persistence.py
```

## Expected Output
```text
tools
```

## Real-World Use Case
A returning learner may want to resume after closing the program.

## Common Mistakes and Best Practices
In-memory sessions disappear when the process ends. SQLite is a learning backend, not a universal production solution.

## Hands-on Exercise
Persist a simple study preference to JSON and read it back. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
Session history describes the present conversation; memory makes useful information retrievable later. Persistence keeps data after the process exits. Artifacts store file-like content separately from ordinary state.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
