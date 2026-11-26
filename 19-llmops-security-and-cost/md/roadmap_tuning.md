# Training and Improving AI Models
**Technical topic:** LLM Training & Tuning

## Learning objective
Building agents normally uses an existing model. Learn prompt improvement, fine-tuning with examples, preference tuning, distillation and efficient adaptation of open models.

## Why do we need it?
Consider this practical task: Compare a clear prompt with an ambiguous one before considering training. The concepts below describe the parts of the system involved.

## Terms explained

### Supervised fine-tuning
Adapts a model using example inputs and outputs.

### Preference tuning
Uses comparisons or preferences to guide model behavior.

### Distillation
Trains a student model to imitate a teacher.

### LoRA
Trains small low-rank updates rather than all model weights.

### Vertex AI tuning jobs
Managed training jobs for supported models.

### Context caching
Reuses eligible model input context; not training.

## Practical example
Compare a clear prompt with an ambiguous one before considering training.

## Code and exercises
Continue with the [existing lesson and its code links](llmops_security_and_cost.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between Supervised fine-tuning and Preference tuning using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
