# Making Multiple AI Agents Work Together
**Technical topic:** Multi-Agent Orchestration

## Learning objective
Use a coordinator to delegate tasks to specialists. Call an agent as a tool or follow a fixed workflow. A2A connects independent agents across applications.

## Why do we need it?
Consider this practical task: Let a coordinator delegate billing and technical questions. The concepts below describe the parts of the system involved.

## Terms explained

### Coordinator
Agent responsible for delegation.

### AgentTool
Calls another agent as a tool and returns its result.

### A2A
Agent-to-Agent protocol for communication across independent systems.

### RemoteA2aAgent
Version-dependent ADK integration for a remote A2A agent.

### Workflow agents
Agents that organize execution order.

## Practical example
Let a coordinator delegate billing and technical questions.

## Code and exercises
Continue with the [existing lesson and its code links](multi_agent_orchestration.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between Coordinator and AgentTool using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
