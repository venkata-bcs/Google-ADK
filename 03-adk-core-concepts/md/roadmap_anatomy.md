# Understanding How AI Agents Work
**Technical topic:** Harness, Runtime & Sandbox

## Learning objective
An agent combines a model, instructions and tools. A harness supports the agent; a runtime runs it; a sandbox restricts code execution. Use the local ADK web interface to inspect each step.

## Why do we need it?
Consider this practical task: Build a greeting assistant and inspect the steps. The concepts below describe the parts of the system involved.

## Terms explained

### Agent / LlmAgent
Model-driven agent with instructions and tools.

### Harness
Supporting code that coordinates the model and tools.

### Runtime
Environment that executes the agent.

### Sandbox
Restricted execution environment; isolation depends on configuration.

### Runner
ADK component that coordinates a run.

### adk web
Local browser interface for development.

### Event inspector
View of messages and actions during a run.

### code_execution
Model tool for supported code execution.

### Agent Engine
Managed cloud hosting name used by the pinned course APIs.

## Practical example
Build a greeting assistant and inspect the steps.

## Code and exercises
Continue with the [existing lesson and its code links](adk_core_concepts.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between Agent / LlmAgent and Harness using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
