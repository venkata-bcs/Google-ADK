# Tracking and Understanding Agent Activities
**Technical topic:** Auditing & Tracing

## Learning objective
Record what happened and follow the sequence of model and tool calls. Learn events, timing spans and cloud tracing without logging secrets.

## Why do we need it?
Consider this practical task: Follow a mock order through a sequence of recorded events. The concepts below describe the parts of the system involved.

## Terms explained

### OpenTelemetry
Standard for collecting monitoring data.

### Span
Timing and metadata for one operation.

### Cloud Trace
Cloud service for viewing traces.

### event.author
Identifies event origin.

### event.actions.state_delta
State changes attached to an event.

### --trace_to_cloud
Version-dependent CLI option for exporting traces.

## Practical example
Follow a mock order through a sequence of recorded events.

## Code and exercises
Continue with the [existing lesson and its code links](debugging_auditing_and_tracing.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between OpenTelemetry and Span using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
