# How Agents Decide What to Do Next
**Technical topic:** Routing & Control Flow

## Learning objective
Run tasks in order, at the same time, or repeatedly. Let a model choose another agent when needed. Graph edges connect steps in graph workflows; ADK 1.x workflow agents use their own structure.

## Why do we need it?
Consider this practical task: Prepare an order, calculate its price and issue a receipt. The concepts below describe the parts of the system involved.

## Terms explained

### SequentialAgent
Runs child agents in order.

### ParallelAgent
Runs child agents concurrently.

### LoopAgent
Repeats child agents.

### max_iterations
Upper limit for repeated iterations.

### sub_agents
Child agents available to a parent.

### transfer_to_agent
Transfers control to another agent.

### Edges
Connections between graph steps; not the same as ADK 1.x agent hierarchy.

## Practical example
Prepare an order, calculate its price and issue a receipt.

## Code and exercises
Continue with the [existing lesson and its code links](workflow_agents.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between SequentialAgent and ParallelAgent using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
