# Getting Started with Google Gemini and ADK
**Technical topic:** Setup, Models & Credentials

## Learning objective
Install the Python toolkits. Learn how an API key or Google Cloud identity lets your program contact Gemini. Make your first request and read the answer.

## Why do we need it?
Consider this practical task: Send a greeting to Gemini. The concepts below describe the parts of the system involved.

## Terms explained

### google-genai
Python package for direct Gemini requests.

### google-adk
Python toolkit for agent applications.

### genai.Client()
Object that connects your code to the model service.

### vertexai=True
Selects the Vertex AI backend with appropriate cloud configuration.

### generate_content
Sends input to a model and returns generated content.

### API key
Secret identifying access to an API.

### Credentials
Information proving identity or authorization.

## Practical example
Send a greeting to Gemini.

## Code and exercises
Continue with the [existing lesson and its code links](getting_started.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between google-genai and google-adk using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
