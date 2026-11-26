# Errors, Retries and Limits

> Tinitiate AI — Google ADK MasterClass | Module 15

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of errors, retries and limits, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–14; install dependencies as described in module 02.

## Introduction — What is it?
A retry repeats a failed operation. A timeout prevents waiting forever. An execution limit bounds agent work.

## Why do we need it?
A temporary service failure should not cause infinite requests or duplicate orders.

## How does it work?
```mermaid
flowchart LR
    N0["Call"] --> N1["Failure"] --> N2["Bounded retry"] --> N3["Success or error"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### ADK runtime limits
Use `RunConfig(max_llm_calls=...)` to bound model calls where supported, `LoopAgent(max_iterations=...)` for loops, and timeouts on external I/O. Handle rate limits with capped exponential backoff and jitter; stop on invalid credentials. This example deliberately omits sleeping so offline tests are fast.

## Code Example
[Open the Python example](../code/errors_and_reliability.py).

```python
def retry(operation, attempts=3):
    if attempts < 1:
        raise ValueError('attempts must be positive')
    for index in range(attempts):
        try:
            return operation()
        except TimeoutError:
            if index == attempts - 1:
                raise
if __name__ == '__main__':
    calls = iter([None, 'ok'])
    def operation():
        value = next(calls)
        if value is None:
            raise TimeoutError('temporary')
        return value
    print(retry(operation))
```

## Code Explanation
A retry repeats a failed operation. A timeout prevents waiting forever. An execution limit bounds agent work. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Runs locally without a model API call.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 15-errors-and-reliability/code/errors_and_reliability.py
```

## Expected Output
```text
ok
```

## Real-World Use Case
A temporary service failure should not cause infinite requests or duplicate orders.

## Common Mistakes and Best Practices
Do not blindly retry writes or authentication errors. Use idempotency keys for side effects and backoff with jitter for transient failures.

## Hands-on Exercise
Implement a maximum-attempt check that accepts 1 to 3 attempts. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
A retry repeats a failed operation. A timeout prevents waiting forever. An execution limit bounds agent work.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
