# Human-in-the-Loop

> Tinitiate AI — Google ADK MasterClass | Module 13

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of human-in-the-loop, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–12; install dependencies as described in module 02.

## Introduction — What is it?
Human-in-the-loop means a person reviews a proposed action before it happens. Approval must apply to the exact action and parameters.

## Why do we need it?
A refund or order should not execute merely because a model requests it.

## How does it work?
```mermaid
flowchart LR
    N0["Proposal"] --> N1["Human review"] --> N2["Approve or reject"] --> N3["Execute or stop"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Native ADK confirmation
For the pinned ADK 1.x API, `FunctionTool(function, require_confirmation=True)` requests confirmation for a tool call. Your client must actually present the request to an authorized human and pass the response back through ADK's confirmation flow. See `apps/approval/agent.py` for a demonstration using a simulated action; it never performs a real order. For production, bind consent to immutable arguments, user identity, expiration and a one-time identifier.

## Code Example
[Open the Python example](../code/human_in_the_loop.py).

```python
def apply_order(order_id: str, approved: bool) -> dict:
    """Simulated application boundary; approval is supplied by trusted UI."""
    if approved is not True:
        return {'status':'rejected'}
    return {'status':'simulated', 'order_id':order_id}
if __name__ == '__main__':
    print(apply_order('A1', False))
    print(apply_order('A1', True))
```

## Code Explanation
Human-in-the-loop means a person reviews a proposed action before it happens. Approval must apply to the exact action and parameters. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Runs locally without a model API call.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 13-human-in-the-loop/code/human_in_the_loop.py
```

## Expected Output
```text
{'status': 'rejected'}
{'status': 'simulated', 'order_id': 'A1'}
```

## Real-World Use Case
A refund or order should not execute merely because a model requests it.

## Common Mistakes and Best Practices
Never accept a model-generated boolean as human consent. The offline example is an application-side simulation.

## Hands-on Exercise
Reject any approval that is not for the requested order ID. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
Human-in-the-loop means a person reviews a proposed action before it happens. Approval must apply to the exact action and parameters.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
