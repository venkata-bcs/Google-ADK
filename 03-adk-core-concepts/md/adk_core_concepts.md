# ADK Core Concepts and Your First Agent

> Tinitiate AI — Google ADK MasterClass | Module 03

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of adk core concepts and your first agent, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–02; install dependencies as described in module 02.

## Introduction — What is it?
An Agent defines its name, model and instructions. The runner executes it, the session records the conversation, and events expose the work as it happens.

## Why do we need it?
Separate the behavior of the assistant from the code that runs it.

## How does it work?
```mermaid
flowchart LR
    N0["User"] --> N1["Runner"] --> N2["Agent"] --> N3["Model"] --> N4["Events"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### First live conversation
From the repository root, copy `.env` into `apps/greeter/.env` (never commit it). Run `adk run apps/greeter` and type `Hello`. Or run `adk web apps` and open the local URL printed in the terminal. The response wording can vary.

### Agent lifecycle
The runner retrieves the session, sends input to the agent, processes model/tool events, saves relevant changes and returns events to the caller. See `apps/greeter/run_agent.py` for a Python runner example.

## Code Example
[Open the Python example](../code/adk_core_concepts.py).

```python
import os
from google.adk.agents import Agent

root_agent = Agent(name='greeter', model=os.getenv('ADK_MODEL', 'gemini-2.5-flash'),
                   instruction='Greet the user in one friendly sentence.')

if __name__ == '__main__':
    print(root_agent.name)
```

## Code Explanation
An Agent defines its name, model and instructions. The runner executes it, the session records the conversation, and events expose the work as it happens. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 03-adk-core-concepts/code/adk_core_concepts.py
```

## Expected Output
```text
greeter (construction only; no model call)
```

## Real-World Use Case
Separate the behavior of the assistant from the code that runs it.

## Common Mistakes and Best Practices
An agent definition alone does not execute a request. Use a runner or ADK CLI.

## Hands-on Exercise
Write a clear instruction for an agent that teaches multiplication in simple language. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
An Agent defines its name, model and instructions. The runner executes it, the session records the conversation, and events expose the work as it happens.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
