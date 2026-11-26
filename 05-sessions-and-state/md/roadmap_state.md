# How Agents Store and Use Information
**Technical topic:** State & Data Management

## Learning objective
Keep working information as named values, such as a customer name or order total. Learn which values belong to a conversation, a user, the application or a single run.

## Why do we need it?
Consider this practical task: Remember the current shopping cart total. The concepts below describe the parts of the system involved.

## Terms explained

### session.state
Named values available during a session.

### user:
State shared across sessions for the same user.

### app:
State shared across the application.

### temp:
State for the current invocation.

### ToolContext.state
Tool interface for reading and updating state.

### output_key
Saves an agent output in a named state field.

### {key?}
Optional state substitution into instructions.

## Practical example
Remember the current shopping cart total.

## Code and exercises
Continue with the [existing lesson and its code links](sessions_and_state.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between session.state and user: using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
