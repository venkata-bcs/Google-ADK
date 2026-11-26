# MCP and A2A Integration

> Tinitiate AI — Google ADK MasterClass | Module 11

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of mcp and a2a integration, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–10; install dependencies as described in module 02.

## Introduction — What is it?
Model Context Protocol (MCP) provides a standard way to expose tools to an agent. Agent-to-Agent (A2A) provides a way for separate agent applications to exchange tasks and messages.

## Why do we need it?
A single agent can reuse a shared inventory tool service or ask a remote specialist for help.

## How does it work?
```mermaid
flowchart LR
    N0["Agent"] --> N1["MCP client"] --> N2["Tool server"] --> N3["Tool result"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Connecting the local MCP server
See `apps/mcp_inventory/agent.py` for an ADK MCP toolset using a stdio connection. The server runs as a child process. A2A differs: the remote party is an agent, typically advertised through an agent card. Learn task IDs, message exchange and authentication before exposing a remote agent. This module includes a working MCP server definition; A2A is an architecture introduction, not a deployed remote service.

## Code Example
[Open the Python example](../code/mcp_and_a2a.py).

```python
from mcp.server.fastmcp import FastMCP
server = FastMCP('training-inventory')
@server.tool()
def stock(item: str) -> int:
    """Return training inventory for an item."""
    return {'tea': 3, 'coffee': 5}.get(item, 0)
if __name__ == '__main__':
    import sys
    if '--serve' in sys.argv:
        server.run(transport='stdio')
    else:
        print(stock('tea'))
```

## Code Explanation
Model Context Protocol (MCP) provides a standard way to expose tools to an agent. Agent-to-Agent (A2A) provides a way for separate agent applications to exchange tasks and messages. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Requires ADK dependencies installed; the example itself does not call Gemini.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 11-mcp-and-a2a/code/mcp_and_a2a.py
```

## Expected Output
```text
3
```

## Real-World Use Case
A single agent can reuse a shared inventory tool service or ask a remote specialist for help.

## Common Mistakes and Best Practices
An MCP server is not automatically trusted. Restrict exposed tools and credentials.

## Hands-on Exercise
Validate an incoming tool name against an explicit allowlist. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
Model Context Protocol (MCP) provides a standard way to expose tools to an agent. Agent-to-Agent (A2A) provides a way for separate agent applications to exchange tasks and messages.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
