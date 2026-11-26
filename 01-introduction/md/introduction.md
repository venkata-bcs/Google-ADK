# Introduction to AI Agents and Google ADK

> Tinitiate AI — Google ADK MasterClass | Module 01

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of introduction to ai agents and google adk, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python: functions, dictionaries and running scripts.

## Introduction — What is it?
A chatbot produces replies. An agent can also choose an action, call a tool and use its result. An LLM is the language model; ADK is the Python framework that connects a model to tools, state and execution. Gemini SDK calls the model directly; ADK manages the agent around it.

## Why do we need it?
A shop assistant must look up stock instead of guessing whether an item is available.

## How does it work?
```mermaid
flowchart LR
    N0["Question"] --> N1["Model"] --> N2["Tool"] --> N3["Result"] --> N4["Reply"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Vocabulary
- **Model:** predicts or generates content.
- **Tool:** a callable capability such as a stock lookup.
- **Agent:** model plus instructions and optional tools.
- **Workflow:** a defined sequence of tasks.
- **Runner:** executes an agent and yields events.

### Gemini SDK vs ADK
Use the SDK when one direct model request is enough; choose ADK when you need agent execution, tools, sessions or orchestration. Both can use Gemini models.

## Code Example
[Open the Python example](../code/introduction.py).

```python
def stock(item):
    return {'coffee': 4, 'tea': 0}.get(item, 0)

def reply(item):
    return f'{item}: {stock(item)} available'

if __name__ == '__main__':
    print(reply('coffee'))
```

## Code Explanation
A chatbot produces replies. An agent can also choose an action, call a tool and use its result. An LLM is the language model; ADK is the Python framework that connects a model to tools, state and execution. Gemini SDK calls the model directly; ADK manages the agent around it. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Runs locally without a model API call.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 01-introduction/code/introduction.py
```

## Expected Output
```text
coffee: 4 available
```

## Real-World Use Case
A shop assistant must look up stock instead of guessing whether an item is available.

## Common Mistakes and Best Practices
Do not confuse a tool result with a model prediction. This offline example simulates a decision; it is not an ADK agent.

## Hands-on Exercise
Add a tea lookup and return its stock count. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
A chatbot produces replies. An agent can also choose an action, call a tool and use its result. An LLM is the language model; ADK is the Python framework that connects a model to tools, state and execution. Gemini SDK calls the model directly; ADK manages the agent around it.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
