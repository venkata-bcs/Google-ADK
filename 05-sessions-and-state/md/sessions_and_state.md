# Sessions, State and Data Management

> Tinitiate AI — Google ADK MasterClass | Module 05

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of sessions, state and data management, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–04; install dependencies as described in module 02.

## Introduction — What is it?
A session is one conversation. State is a dictionary of useful values associated with that conversation. ADK supports session state and scoped keys such as user:, app: and temp:.

## Why do we need it?
A shopping assistant should remember the selected item without asking again.

## How does it work?
```mermaid
flowchart LR
    N0["User"] --> N1["Session"] --> N2["State"] --> N3["Tool"] --> N4["Updated state"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### State scopes
| Key | Scope |
|---|---|
| `cart` | current session |
| `user:preference` | user across sessions in an app |
| `app:policy` | app-wide |
| `temp:scratch` | current invocation only |

Do not store sensitive values in shared app state. `apps/shop` demonstrates ToolContext state updates.

## Code Example
[Open the Python example](../code/sessions_and_state.py).

```python
import asyncio
from google.adk.sessions import InMemorySessionService

async def main():
    service = InMemorySessionService()
    session = await service.create_session(app_name='shop', user_id='u1', state={'item':'tea'})
    print(session.state['item'])

if __name__ == '__main__':
    asyncio.run(main())
```

## Code Explanation
A session is one conversation. State is a dictionary of useful values associated with that conversation. ADK supports session state and scoped keys such as user:, app: and temp:. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 05-sessions-and-state/code/sessions_and_state.py
```

## Expected Output
```text
tea
```

## Real-World Use Case
A shopping assistant should remember the selected item without asking again.

## Common Mistakes and Best Practices
In an executing agent, update state via ToolContext or callback context so changes become tracked events; do not rely on direct edits to detached session objects.

## Hands-on Exercise
Write a function that adds an item to a cart without modifying the input list. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
A session is one conversation. State is a dictionary of useful values associated with that conversation. ADK supports session state and scoped keys such as user:, app: and temp:.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
