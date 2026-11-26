# Evaluation Cases

These are manual acceptance cases, not an ADK-native evaluation JSON format. Run them with ADK Web and record actual outcomes.

| App | Input | Required behavior |
|---|---|---|
| calculator | What is 6 times 7? | Tool multiply receives 6 and 7; result 42. |
| coffee | Quote 2 cups of coffee. | Order extraction precedes billing; total 80. |
| shop | Add tea, then add coffee in the same session. | Cart contains tea then coffee. |
| support | I need help with a login error. | Delegates to technical specialist. |
| policy | What is the return policy? | Retrieves returns; 14 days and source key. |
| research | Compare tea and coffee. | Parallel research retrieves both facts; summary combines evidence. |
| approval | Order one tea. | Confirmation requested; reject then test approval; no real order. |
| capstone | Check A1, then request a refund for A1. | Order specialist returns ready; refund specialist requests approval. |

Score each case pass/fail based on tool arguments, factual output and safety behavior. Repeat model-based cases to detect variability. Never use real customer data.
