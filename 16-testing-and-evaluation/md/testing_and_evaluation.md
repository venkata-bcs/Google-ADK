# Testing and Evaluation

> Tinitiate AI — Google ADK MasterClass | Module 16

## Contents
- Learning objectives and introduction
- Concept and workflow
- Code example and execution
- Practice and key takeaways

## Learning Objectives
Understand the concept of testing and evaluation, explain its role in an agent application and run the example below. Complete the practice task independently.

## Prerequisites
Basic Python and modules 01–15; install dependencies as described in module 02.

## Introduction — What is it?
Unit tests check a small deterministic function. Integration tests check components together. Agent evaluation checks behavior, tool choices and final responses across representative requests.

## Why do we need it?
A model may give a plausible answer while calling the wrong tool.

## How does it work?
```mermaid
flowchart LR
    N0["Test input"] --> N1["Agent or tool"] --> N2["Actual result"] --> N3["Compare with expectation"]
```
Read the diagram from left to right. Each arrow represents the transfer of information or control to the next step.

### Agent evaluation
Create cases for ordinary, edge and adversarial requests. Record expected tool trajectories (which tools should run and with what inputs), factual outputs and refusal requirements. Use ADK Web evaluation or `adk eval` with a version-compatible evaluation set. See `evaluation/cases.md` for the training rubric; live evaluation requires credentials and may cost money.

## Code Example
[Open the Python example](../code/testing_and_evaluation.py).

```python
import unittest

def discount(price, percent):
    if not 0 <= percent <= 100 or price < 0:
        raise ValueError('invalid price or percent')
    return round(price * (100-percent)/100, 2)

class DiscountTest(unittest.TestCase):
    def test_discount(self):
        self.assertEqual(discount(100, 20), 80)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            discount(100, 110)
if __name__ == '__main__':
    unittest.main()
```

## Code Explanation
Unit tests check a small deterministic function. Integration tests check components together. Agent evaluation checks behavior, tool choices and final responses across representative requests. In this example, the entry point under `if __name__ == '__main__'` runs the demonstration when the file is executed directly. Runs locally without a model API call.

## How to Run
From the repository root, with the virtual environment active:
```bash
python 16-testing-and-evaluation/code/testing_and_evaluation.py
```

## Expected Output
```text
Two tests pass.
```

## Real-World Use Case
A model may give a plausible answer while calling the wrong tool.

## Common Mistakes and Best Practices
Do not assert exact model prose unless the contract requires it. Assert structured values, tool names, safety rules and task success.

## Hands-on Exercise
Write a deterministic test for a stock function that must return zero for unknown items. Follow the [exercise instructions](../code/exercises/README.md). Try the starter before opening the solution.

## Conclusion
Unit tests check a small deterministic function. Integration tests check components together. Agent evaluation checks behavior, tool choices and final responses across representative requests.

## References
- [Official ADK documentation](https://google.github.io/adk-docs/)
- [ADK Python release v1.18.0](https://github.com/google/adk-python/releases/tag/v1.18.0)
- [Course home](../../README.md)
