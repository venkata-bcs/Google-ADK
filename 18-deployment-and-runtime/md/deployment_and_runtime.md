# Deployment and Agent Runtime

> Tinitiate AI — Google ADK MasterClass | Module 18

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of deployment and agent runtime, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–17; install dependencies as described in module 02.

## Introduction — What is it?
Deployment makes an agent available outside your development terminal. A runtime hosts execution and connects to session and other services. A sandbox restricts what untrusted code can do.

## Why do we need it?
A web application needs a service endpoint rather than a developer manually running Python.

## How does it work?
```mermaid
flowchart LR
    N0["Frontend"] --> N1["Authenticated API"] --> N2["Runner"] --> N3["Services"] --> N4["Response"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Local REST service
`adk api_server apps` starts the local API. Open the printed local address plus `/docs` to inspect the API contract. Create a session before sending a run request.
### Container and managed service
See root `Dockerfile` for a local container example. Build using `docker build -t adk-training .` and run with `docker run --rm --env-file .env -p 127.0.0.1:8000:8000 adk-training`. For production use authenticated Cloud Run or the managed Google agent runtime with IAM, service accounts, durable sessions, monitoring and budget controls. Deployment is optional, not performed by this course. Never use arbitrary untrusted code execution without isolation.

## Code Example
[Open the Python example](../code/deployment_and_runtime.py).

```python
import os

def configuration():
    return {'host':'127.0.0.1', 'port':int(os.getenv('PORT','8000'))}
if __name__ == '__main__':
    print(configuration())
```

## Code Explanation
Deployment makes an agent available outside your development terminal. A runtime hosts execution and connects to session and other services. A sandbox restricts what untrusted code can do. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Runs locally without a model API call.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 18-deployment-and-runtime/code/deployment_and_runtime.py
```

## Expected Output
```text
{'host': '127.0.0.1', 'port': 8000} (default)
```

## Real-World Use Case
A web application needs a service endpoint rather than a developer manually running Python.

## Common Mistakes and Best Practices
ADK Web is a development UI, not a production authentication layer. Do not expose local training services publicly.

## Hands-on Exercise
Read a port and reject values outside 1–65535. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
Deployment makes an agent available outside your development terminal. A runtime hosts execution and connects to session and other services. A sandbox restricts what untrusted code can do.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
