# Real-World Projects

> Tinitiate AI — Google ADK MasterClass | Module 20

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of real-world projects, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–19; install dependencies as described in module 02.

## Introduction — What is it?
A complete agent application combines a model, instructions, validated tools, session state, a runner and tests. Start small and add complexity only when a requirement needs it.

## Why do we need it?
Students need to understand how separate concepts fit together in a working application.

## How does it work?
```mermaid
flowchart LR
    N0["User"] --> N1["Support coordinator"] --> N2["Specialist"] --> N3["Tool"] --> N4["Validated response"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Project catalog
See `projects/README.md` for eight guided builds. Each uses a local ADK app or a specified extension of one. The integrated support capstone uses specialist agents, read-only tools and an approval simulation; it is a teaching application, not a live enterprise deployment.

## Code Example
[Open the Python example](../code/real_world_projects.py).

```python
def order_status(order_id: str) -> dict:
    """Read a simulated public training order."""
    orders = {'A1':'ready', 'A2':'preparing'}
    return {'order_id':order_id,'status':orders[order_id]} if order_id in orders else {'error':'unknown order'}
if __name__ == '__main__':
    print(order_status('A1'))
```

## Code Explanation
A complete agent application combines a model, instructions, validated tools, session state, a runner and tests. Start small and add complexity only when a requirement needs it. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Runs locally without a model API call.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 20-real-world-projects/code/real_world_projects.py
```

## Expected Output
```text
{'order_id': 'A1', 'status': 'ready'}
```

## Real-World Use Case
Students need to understand how separate concepts fit together in a working application.

## Common Mistakes and Best Practices
Do not build a production-grade application by connecting every feature at once. Start with a working read-only path and add tests at each step.

## Hands-on Exercise
Add A3 with status shipped; return an error for unknown IDs. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
A complete agent application combines a model, instructions, validated tools, session state, a runner and tests. Start small and add complexity only when a requirement needs it.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
