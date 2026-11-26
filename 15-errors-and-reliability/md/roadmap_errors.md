# Handling Errors and Failed Tasks
**Technical topic:** Errors, Retries & Limits

## Learning objective
Recognize service errors, retry temporary failures with a limit, and handle answers stopped by length or safety restrictions.

## Why do we need it?
Consider this practical task: Simulate a temporary service outage without making an API request. The concepts below describe the parts of the system involved.

## Terms explained

### errors.APIError
Exception representing model service errors.

### 429 RESOURCE_EXHAUSTED
Quota or rate limit problem.

### 503 UNAVAILABLE
Service temporarily unavailable.

### HttpRetryOptions
Configures retry behavior in supported SDK clients.

### finish_reason
Reason generation stopped.

### MAX_TOKENS
Output reached a configured limit.

### SAFETY
Generation stopped for a safety reason.

### Error callback
Function invoked on an error when supported by the installed version.

## Practical example
Simulate a temporary service outage without making an API request.

## Code and exercises
Continue with the [existing lesson and its code links](errors_and_reliability.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between errors.APIError and 429 RESOURCE_EXHAUSTED using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
