# Structured Output and Streaming

> Tinitiate AI — Google ADK MasterClass | Module 09

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of structured output and streaming, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–08; install dependencies as described in module 02.

## Introduction — What is it?
Structured output gives a response a known shape, such as a JSON object. Streaming delivers intermediate events while the agent runs.

## Why do we need it?
An application can read a product name and price from a validated object instead of guessing from prose.

## How does it work?
```mermaid
flowchart LR
    N0["Model"] --> N1["Schema"] --> N2["Validated object"] --> N3["UI"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Streaming with the runner
`async for event in runner.run_async(...):` yields events. Check `event.is_final_response()` before treating text as the final answer. To request token streaming use `RunConfig(streaming_mode=StreamingMode.SSE)` from `google.adk.agents.run_config` where supported. The starter runner demonstrates event iteration. Structured output may restrict tool use depending on model/version; keep the first schema example tool-free.

## Code Example
[Open the Python example](../code/structured_output_and_streaming.py).

```python
import os
from pydantic import BaseModel, Field
from google.adk.agents import Agent

class Product(BaseModel):
    name: str
    price: int = Field(ge=0)

root_agent = Agent(name='extractor', model=os.getenv('ADK_MODEL','gemini-2.5-flash'),
                   instruction='Extract product and integer price.', output_schema=Product)
if __name__ == '__main__':
    print(Product.model_validate_json('{"name":"tea","price":20}').model_dump())
```

## Code Explanation
Structured output gives a response a known shape, such as a JSON object. Streaming delivers intermediate events while the agent runs. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 09-structured-output-and-streaming/code/structured_output_and_streaming.py
```

## Expected Output
```text
{'name': 'tea', 'price': 20}
```

## Real-World Use Case
An application can read a product name and price from a validated object instead of guessing from prose.

## Common Mistakes and Best Practices
Do not execute actions from partial streamed JSON. Validate final output first.

## Hands-on Exercise
Validate that a quantity is an integer greater than zero. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
Structured output gives a response a known shape, such as a JSON object. Streaming delivers intermediate events while the agent runs.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
