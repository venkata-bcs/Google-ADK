# Making AI Agents Safe and Reliable
**Technical topic:** Guardrails & Safety

## Learning objective
Check requests, tool inputs and model answers using callbacks and safety filters. Restrict actions independently of model instructions; explore cloud screening with Model Armor.

## Why do we need it?
Consider this practical task: Reject an invalid order quantity before a tool runs. The concepts below describe the parts of the system involved.

## Terms explained

### before_model_callback
Runs before a model request.

### before_tool_callback
Runs before a tool executes.

### after_model_callback
Runs after a model response.

### safety_settings
Supported model content safety configuration.

### Model Armor
Cloud service for screening AI inputs and outputs.

## Practical example
Reject an invalid order quantity before a tool runs.

## Code and exercises
Continue with the [existing lesson and its code links](callbacks_and_guardrails.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between before_model_callback and before_tool_callback using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
