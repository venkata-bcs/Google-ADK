# Installation and Environment Setup

> Tinitiate AI — Google ADK MasterClass | Module 02

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of installation and environment setup, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python: functions, dictionaries and running scripts.

## Introduction — What is it?
A virtual environment is an isolated place for Python packages. An API key authenticates requests to a model provider.

## Why do we need it?
Separate training dependencies from other projects and avoid exposing secrets.

## How does it work?
```mermaid
flowchart LR
    N0["Python"] --> N1["Virtual environment"] --> N2["ADK"] --> N3["Local verification"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Windows (Command Prompt)
```bat
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
copy .env.example .env
```
### macOS / Linux
```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```
Edit `.env` locally with a key from [Google AI Studio](https://aistudio.google.com/apikey) and a model available to your account. Run the verification script from the repository root. Live examples may incur charges.

## Code Example
[Open the Python example](../code/getting_started.py).

```python
from importlib.metadata import version
from google.adk.agents import Agent

if __name__ == '__main__':
    print('ADK version:', version('google-adk'))
    print('Agent import OK')
```

## Code Explanation
A virtual environment is an isolated place for Python packages. An API key authenticates requests to a model provider. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 02-getting-started/code/getting_started.py
```

## Expected Output
```text
ADK version: 1.18.0
Agent import OK
```

## Real-World Use Case
Separate training dependencies from other projects and avoid exposing secrets.

## Common Mistakes and Best Practices
Never paste your API key into Python code or commit .env. ADK import checks require the installed package.

## Hands-on Exercise
Check whether the model environment variable has been configured without printing its value. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
A virtual environment is an isolated place for Python packages. An API key authenticates requests to a model provider.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
