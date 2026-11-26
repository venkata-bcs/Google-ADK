# Giving AI Agents Tools to Perform Tasks
**Technical topic:** Function Calling & Tools

## Learning objective
Let a model request a Python function such as a price lookup. Compare automatic and manual execution. Request answers in a predictable format using a schema.

## Why do we need it?
Consider this practical task: Look up a product price from a Python dictionary. The concepts below describe the parts of the system involved.

## Terms explained

### Automatic function calling
SDK executes supported Python functions and returns results to model.

### Manual function calling
Application inspects a request and executes the chosen function itself.

### FunctionDeclaration
Describes a tool and its parameters.

### Pydantic
Python library for defining and validating data shapes.

### response_schema
Defines the desired response structure.

### response.parsed
Parsed structured output when available.

### Built-in tools
Tools supplied by the platform.

## Practical example
Look up a product price from a Python dictionary.

## Code and exercises
Continue with the [existing lesson and its code links](function_calling_and_tools.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between Automatic function calling and Manual function calling using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
