# Getting Human Approval Before Taking Action
**Technical topic:** Human-in-the-Loop (HITL)

## Learning objective
Pause sensitive actions until a person approves or rejects them. Learn how a long-running task can return a result later.

## Why do we need it?
Consider this practical task: Require approval before placing a mock order. The concepts below describe the parts of the system involved.

## Terms explained

### FunctionTool
Wraps a function as an ADK tool.

### require_confirmation
Requests approval before tool execution in supported versions.

### LongRunningFunctionTool
Represents work that returns a result later.

### Confirmation events
Messages recording a request for approval and its response.

## Practical example
Require approval before placing a mock order.

## Code and exercises
Continue with the [existing lesson and its code links](human_in_the_loop.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between FunctionTool and require_confirmation using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
