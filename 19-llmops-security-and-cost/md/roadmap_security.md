# Protecting Data, Managing Access and Controlling Costs
**Technical topic:** Security, Identity & Cost

## Learning objective
Restrict access using cloud identities and permissions. Protect data with encryption and service boundaries. Track tokens, reuse context where supported and configure model-specific reasoning limits.

## Why do we need it?
Consider this practical task: Count request usage and restrict access to a mock resource. The concepts below describe the parts of the system involved.

## Terms explained

### caches.create
Creates explicit cached content where supported.

### cached_content
Reference to cached input context.

### ThinkingConfig
Model-specific reasoning configuration.

### usage_metadata
Reports usage such as token counts.

### IAM
Identity and access management.

### Service account
Identity used by an application.

### VPC-SC
Service perimeter controls for supported Google Cloud services.

### CMEK
Customer-managed encryption keys.

## Practical example
Count request usage and restrict access to a mock resource.

## Code and exercises
Continue with the [existing lesson and its code links](llmops_security_and_cost.md).
For cloud-only concepts, the existing local example is an analogy or partial demonstration, not a verified cloud lab. Check the official API reference and model support before running cloud code.

## Check your understanding
Explain the difference between caches.create and cached_content using the practical example.

## References
- [ADK documentation](https://google.github.io/adk-docs/)
- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
