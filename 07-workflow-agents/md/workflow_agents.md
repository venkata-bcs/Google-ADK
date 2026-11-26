# Workflow Agents and Control Flow

> Tinitiate AI — Google ADK MasterClass | Module 07

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of workflow agents and control flow, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–06; install dependencies as described in module 02.

## Introduction — What is it?
Sequential agents run one after another. Parallel agents run independent tasks concurrently. Loop agents repeat a group of tasks, with an explicit bound or exit condition.

## Why do we need it?
A report must be drafted before it is reviewed; independent checks can run together.

## How does it work?
```mermaid
flowchart LR
    N0["Input"] --> N1["Writer"] --> N2["Reviewer"] --> N3["Output"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Choosing a workflow
Use `SequentialAgent(sub_agents=[a,b])` when b needs a's result; `ParallelAgent(sub_agents=[a,b])` for independent tasks with distinct output keys; `LoopAgent(sub_agents=[a,b], max_iterations=3)` for bounded refinement. Create distinct agent instances for each parent. A model-driven branch can delegate to a sub-agent; deterministic branching belongs in Python or a custom agent.

This course uses the ADK 1.x workflow-agent API. Newer ADK 2.x graph Workflow APIs are a separate optional migration path; do not mix imports across versions.

## Code Example
[Open the Python example](../code/workflow_agents.py).

```python
import os
from google.adk.agents import Agent, SequentialAgent, ParallelAgent, LoopAgent
model = os.getenv('ADK_MODEL','gemini-2.5-flash')
writer = Agent(name='writer', model=model, instruction='Draft a short answer.', output_key='draft')
reviewer = Agent(name='reviewer', model=model, instruction='Review this draft: {draft}')
root_agent = SequentialAgent(name='writing_flow', sub_agents=[writer, reviewer])
if __name__ == '__main__':
    print([a.name for a in root_agent.sub_agents])
```

## Code Explanation
Sequential agents run one after another. Parallel agents run independent tasks concurrently. Loop agents repeat a group of tasks, with an explicit bound or exit condition. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 07-workflow-agents/code/workflow_agents.py
```

## Expected Output
```text
['writer', 'reviewer']
```

## Real-World Use Case
A report must be drafted before it is reviewed; independent checks can run together.

## Common Mistakes and Best Practices
Do not let loops run indefinitely or have parallel agents overwrite the same output key.

## Hands-on Exercise
Implement a bounded loop that stops when a counter reaches 3. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
Sequential agents run one after another. Parallel agents run independent tasks concurrently. Loop agents repeat a group of tasks, with an explicit bound or exit condition.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
