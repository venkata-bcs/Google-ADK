# Debugging, Auditing and Tracing

> Tinitiate AI — Google ADK MasterClass | Module 17

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of debugging, auditing and tracing, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–16; install dependencies as described in module 02.

## Introduction — What is it?
Logs describe what happened. A trace connects related steps within a request. An audit trail records important decisions and actions.

## Why do we need it?
When an answer is wrong, inspect whether retrieval failed, a tool failed or the model ignored evidence.

## How does it work?
```mermaid
flowchart LR
    N0["Request ID"] --> N1["Agent event"] --> N2["Tool event"] --> N3["Final status"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Debugging in ADK Web
Run `adk web apps`, select calculator, ask a multiplication question, then inspect the event/trace panels. Identify the function call, arguments, result and final response. Use a correlation ID across services; configure OpenTelemetry or cloud tracing only with appropriate access and retention controls.

## Code Example
[Open the Python example](../code/debugging_auditing_and_tracing.py).

```python
import logging
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger('training')
def audit(request_id, action, status):
    logger.info('request=%s action=%s status=%s', request_id, action, status)
if __name__ == '__main__':
    audit('demo-1','stock_lookup','ok')
```

## Code Explanation
Logs describe what happened. A trace connects related steps within a request. An audit trail records important decisions and actions. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Runs locally without a model API call.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 17-debugging-auditing-and-tracing/code/debugging_auditing_and_tracing.py
```

## Expected Output
```text
request=demo-1 action=stock_lookup status=ok
```

## Real-World Use Case
When an answer is wrong, inspect whether retrieval failed, a tool failed or the model ignored evidence.

## Common Mistakes and Best Practices
Do not log API keys, full private prompts or unnecessary personal data.

## Hands-on Exercise
Return a safe log record containing only request ID and status. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
Logs describe what happened. A trace connects related steps within a request. An audit trail records important decisions and actions.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
