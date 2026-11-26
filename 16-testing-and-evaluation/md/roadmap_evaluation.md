# Checking Whether Agents Work Correctly
**Technical topic:** Testing & Evaluation

## Learning objective
Test ordinary code without model calls. Compare agent answers and the tools used against expected results. Use repeatable evaluation cases.

## Why do we need it?
Consider this practical task: Compare an agent response with an expected answer. The concepts below describe the parts of the system involved.

## Terms explained

### adk eval
Command for running supported agent evaluation cases.

### .test.json
Evaluation case file convention.

### AgentEvaluator.evaluate
Evaluation API used in tests.

### pytest
Python testing framework.

### tool_trajectory_avg_score
Compares tool usage with reference trajectory.

### response_match_score
Compares generated answer with reference according to configured metric.

### Vertex AI evaluation
Managed model and application evaluation capabilities.

## Practical example
Compare an agent response with an expected answer.

## Code and exercises
Continue with the [existing lesson and its code links](testing_and_evaluation.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between adk eval and .test.json using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
