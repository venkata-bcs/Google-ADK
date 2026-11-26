# LLMOps, Security and Cost Management

> Tinitiate AI — Google ADK MasterClass | Module 19

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of llmops, security and cost management, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–18; install dependencies as described in module 02.

## Introduction — What is it?
LLMOps is the practice of operating model-powered applications reliably. Tuning adapts a supported model using training examples; it is not the same as changing instructions or adding RAG.

## Why do we need it?
A production system must protect data, measure behavior and keep model costs within a budget.

## How does it work?
```mermaid
flowchart LR
    N0["Request"] --> N1["Policy"] --> N2["Model usage"] --> N3["Monitor"] --> N4["Improve"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Improvement ladder
Start with clearer instructions; add tools or RAG for missing facts; evaluate failures; consider supported tuning only when examples show a repeatable gap. Keep evaluation data separate from training data. For deployment use least-privilege service accounts, secret storage, authenticated endpoints, per-user quotas and budget alerts. Edge deployment may require a smaller/local model; cloud Gemini calls still require connectivity.

## Code Example
[Open the Python example](../code/llmops_security_and_cost.py).

```python
def estimate(input_tokens, output_tokens, input_rate, output_rate):
    """Rates are hypothetical currency units per million tokens."""
    if min(input_tokens, output_tokens, input_rate, output_rate) < 0:
        raise ValueError('negative input')
    return (input_tokens*input_rate + output_tokens*output_rate)/1_000_000
if __name__ == '__main__':
    print(f'{estimate(1000,500,1,2):.4f}')
```

## Code Explanation
LLMOps is the practice of operating model-powered applications reliably. Tuning adapts a supported model using training examples; it is not the same as changing instructions or adding RAG. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Runs locally without a model API call.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 19-llmops-security-and-cost/code/llmops_security_and_cost.py
```

## Expected Output
```text
0.0020 (hypothetical rates, not actual Gemini prices)
```

## Real-World Use Case
A production system must protect data, measure behavior and keep model costs within a budget.

## Common Mistakes and Best Practices
Never use sample token rates as live billing rates. Check provider pricing, quotas, caching and tool charges.

## Hands-on Exercise
Reject requests when the estimated token count exceeds a configured budget. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
LLMOps is the practice of operating model-powered applications reliably. Tuning adapts a supported model using training examples; it is not the same as changing instructions or adding RAG.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
