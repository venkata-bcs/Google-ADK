# Function Calling and Tools

> Tinitiate AI — Google ADK MasterClass | Module 04

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of function calling and tools, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–03; install dependencies as described in module 02.

## Introduction — What is it?
A function tool is a Python function exposed to an agent. Its name, type hints and docstring help the model choose it and supply arguments.

## Why do we need it?
A calculator or database can provide exact facts the model should not invent.

## How does it work?
```mermaid
flowchart LR
    N0["Question"] --> N1["Agent"] --> N2["Function"] --> N3["Dictionary"] --> N4["Agent"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Built-in vs custom tools
A custom function handles your own logic; built-in tools can provide capabilities such as search or code execution subject to model support. Do not assume every tool combination is supported. In `apps/calculator`, ask `What is 6 times 7?` and inspect the tool call in ADK Web.

## Code Example
[Open the Python example](../code/function_calling_and_tools.py).

```python
from google.adk.agents import Agent
import os

def multiply(a: int, b: int) -> dict:
    """Multiply two integers and return the result."""
    return {'result': a * b}

root_agent = Agent(name='calculator', model=os.getenv('ADK_MODEL','gemini-2.5-flash'),
                   instruction='Use multiply for multiplication questions.', tools=[multiply])
if __name__ == '__main__':
    print(multiply(6, 7))
```

## Code Explanation
A function tool is a Python function exposed to an agent. Its name, type hints and docstring help the model choose it and supply arguments. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 04-function-calling-and-tools/code/function_calling_and_tools.py
```

## Expected Output
```text
{'result': 42}
```

## Real-World Use Case
A calculator or database can provide exact facts the model should not invent.

## Common Mistakes and Best Practices
Do not expose tools that allow arbitrary shell commands or unrestricted database writes. Validate arguments inside the tool.

## Hands-on Exercise
Implement a price calculator that multiplies price by quantity; reject negative inputs. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
A function tool is a Python function exposed to an agent. Its name, type hints and docstring help the model choose it and supply arguments.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
