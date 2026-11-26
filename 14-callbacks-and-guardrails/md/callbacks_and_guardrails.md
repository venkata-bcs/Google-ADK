# Callbacks, Plugins and Guardrails

> Tinitiate AI — Google ADK MasterClass | Module 14

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of callbacks, plugins and guardrails, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–13; install dependencies as described in module 02.

## Introduction — What is it?
A callback is code that runs at a particular point in agent execution. A guardrail checks whether an input or action is allowed. Plugins can apply reusable behavior across an application.

## Why do we need it?
A support assistant must not query another customer account simply because someone asks.

## How does it work?
```mermaid
flowchart LR
    N0["Tool request"] --> N1["Validation"] --> N2["Execute or block"] --> N3["Result"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Callback points
Before/after agent, model and tool callbacks allow observation or intervention. A before-tool callback can return a result to skip execution; returning None allows normal execution. Production plugins can centralize checks and telemetry. This example uses a fixed demo authorization rule; real authorization must use authenticated identity.

## Code Example
[Open the Python example](../code/callbacks_and_guardrails.py).

```python
import os
from google.adk.agents import Agent
from google.adk.tools.base_tool import BaseTool
from google.adk.tools.tool_context import ToolContext

def lookup(order_id: str) -> dict:
    """Look up a training order."""
    return {'order_id':order_id, 'status':'ready'}

def guard(tool: BaseTool, args: dict, tool_context: ToolContext):
    if tool.name == 'lookup' and args.get('order_id') != 'A1':
        return {'error':'not authorized'}
    return None

root_agent = Agent(name='guarded', model=os.getenv('ADK_MODEL','gemini-2.5-flash'), instruction='Look up only demo order A1.', tools=[lookup], before_tool_callback=guard)
if __name__ == '__main__':
    print(root_agent.name)
```

## Code Explanation
A callback is code that runs at a particular point in agent execution. A guardrail checks whether an input or action is allowed. Plugins can apply reusable behavior across an application. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 14-callbacks-and-guardrails/code/callbacks_and_guardrails.py
```

## Expected Output
```text
guarded
```

## Real-World Use Case
A support assistant must not query another customer account simply because someone asks.

## Common Mistakes and Best Practices
Prompt instructions alone are not access control. Enforce authorization in application and tool code.

## Hands-on Exercise
Check that a requested order belongs to the authenticated user using a dictionary. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
A callback is code that runs at a particular point in agent execution. A guardrail checks whether an input or action is allowed. Plugins can apply reusable behavior across an application.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
