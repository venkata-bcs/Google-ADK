# How to Start, Run and Stop an Agent
**Technical topic:** Calling, Starting & Stopping

## Learning objective
Create a conversation, send a request and read the events as work happens. Recognize the final answer, limit model calls and stop repeating workflows.

## Why do we need it?
Consider this practical task: Send a greeting, inspect events and find the final response. The concepts below describe the parts of the system involved.

## Terms explained

### create_session
Creates conversation storage.

### runner.run_async
Runs a request and yields events asynchronously.

### Event
Record of a model or tool action.

### State delta
Changed state values recorded during a run.

### is_final_response()
Identifies an event considered a final response.

### RunConfig
Settings for a run.

### max_llm_calls
Limits model calls.

### actions.escalate
Signal used to exit an enclosing loop.

## Practical example
Send a greeting, inspect events and find the final response.

## Code and exercises
Continue with the [existing lesson and its code links](adk_core_concepts.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between create_session and runner.run_async using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
