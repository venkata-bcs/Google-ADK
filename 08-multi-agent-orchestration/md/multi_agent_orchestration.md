# Multi-Agent Orchestration

> Tinitiate AI — Google ADK MasterClass | Module 08

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of multi-agent orchestration, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–07; install dependencies as described in module 02.

## Introduction — What is it?
A parent agent can delegate to specialized sub-agents. An AgentTool instead calls another agent as a tool and returns its result to the caller.

## Why do we need it?
A support system can send billing questions to a billing specialist and technical questions to a technical specialist.

## How does it work?
```mermaid
flowchart LR
    N0["Customer"] --> N1["Coordinator"] --> N2["Specialist"] --> N3["Reply"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Delegation vs tool calls
Use `sub_agents` when the specialist should take over the conversation. Use `AgentTool(agent=...)` from `google.adk.tools.agent_tool` when the parent needs a specialist result and should retain control. Never reuse the same child agent under multiple parents.

## Code Example
[Open the Python example](../code/multi_agent_orchestration.py).

```python
import os
from google.adk.agents import Agent
model = os.getenv('ADK_MODEL','gemini-2.5-flash')
billing = Agent(name='billing', model=model, description='Handles invoices and refunds', instruction='Explain refund policy; never issue refunds.')
tech = Agent(name='technical', model=model, description='Handles login and errors', instruction='Give safe troubleshooting steps.')
root_agent = Agent(name='support', model=model, instruction='Delegate to the appropriate specialist.', sub_agents=[billing, tech])
if __name__ == '__main__':
    print([a.name for a in root_agent.sub_agents])
```

## Code Explanation
A parent agent can delegate to specialized sub-agents. An AgentTool instead calls another agent as a tool and returns its result to the caller. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 08-multi-agent-orchestration/code/multi_agent_orchestration.py
```

## Expected Output
```text
['billing', 'technical']
```

## Real-World Use Case
A support system can send billing questions to a billing specialist and technical questions to a technical specialist.

## Common Mistakes and Best Practices
Model-based routing can be wrong. Use deterministic routing or human confirmation for consequential actions.

## Hands-on Exercise
Route messages containing refund to billing, error to technical, and everything else to general. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
A parent agent can delegate to specialized sub-agents. An AgentTool instead calls another agent as a tool and returns its result to the caller.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
