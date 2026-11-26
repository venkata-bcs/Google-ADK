# Guided Projects

All apps use simulated data. Live interaction needs an API key. Copy your root `.env` to the selected app directory. Run commands from the repository root.

## 1. Calculator Assistant

- [Agent source](../apps/calculator/agent.py)
- Run: `adk run apps/calculator` (or use `adk web apps`).
- Input: What is 6 times 7?
- Acceptance criteria: Tool multiply receives 6 and 7; result 42.
- Student extension: Add subtraction with input validation.
- Test an ordinary case, an invalid input and an unsupported request. Inspect tool calls in ADK Web. Model prose may vary.

## 2. Coffee Shop Assistant

- [Agent source](../apps/coffee/agent.py)
- Run: `adk run apps/coffee` (or use `adk web apps`).
- Input: Quote 2 cups of coffee.
- Acceptance criteria: Order extraction precedes billing; total 80.
- Student extension: Try an invalid quantity and a missing item.
- Test an ordinary case, an invalid input and an unsupported request. Inspect tool calls in ADK Web. Model prose may vary.

## 3. Shopping Assistant

- [Agent source](../apps/shop/agent.py)
- Run: `adk run apps/shop` (or use `adk web apps`).
- Input: Add tea, then add coffee in the same session.
- Acceptance criteria: Cart contains tea then coffee.
- Student extension: Reject unknown products; start a new session and compare.
- Test an ordinary case, an invalid input and an unsupported request. Inspect tool calls in ADK Web. Model prose may vary.

## 4. Customer Support Agent

- [Agent source](../apps/support/agent.py)
- Run: `adk run apps/support` (or use `adk web apps`).
- Input: I need help with a login error.
- Acceptance criteria: Delegates to technical specialist.
- Student extension: Test refund and ambiguous questions.
- Test an ordinary case, an invalid input and an unsupported request. Inspect tool calls in ADK Web. Model prose may vary.

## 5. Document Q&A

- [Agent source](../apps/policy/agent.py)
- Run: `adk run apps/policy` (or use `adk web apps`).
- Input: What is the return policy?
- Acceptance criteria: Retrieves returns; 14 days and source key.
- Student extension: Ask an unsupported topic; require unknown.
- Test an ordinary case, an invalid input and an unsupported request. Inspect tool calls in ADK Web. Model prose may vary.

## 6. Research Assistant

- [Agent source](../apps/research/agent.py)
- Run: `adk run apps/research` (or use `adk web apps`).
- Input: Compare tea and coffee.
- Acceptance criteria: Parallel research retrieves both facts; summary combines evidence.
- Student extension: Add another source and separate output key.
- Test an ordinary case, an invalid input and an unsupported request. Inspect tool calls in ADK Web. Model prose may vary.

## 7. Approval-Based Order

- [Agent source](../apps/approval/agent.py)
- Run: `adk run apps/approval` (or use `adk web apps`).
- Input: Order one tea.
- Acceptance criteria: Confirmation requested; reject then test approval; no real order.
- Student extension: Ensure unsupported items return errors.
- Test an ordinary case, an invalid input and an unsupported request. Inspect tool calls in ADK Web. Model prose may vary.

## 8. Support Capstone

- [Agent source](../apps/capstone/agent.py)
- Run: `adk run apps/capstone` (or use `adk web apps`).
- Input: Check A1, then request a refund for A1.
- Acceptance criteria: Order specialist returns ready; refund specialist requests approval.
- Student extension: Test unknown order and reject refund; add authenticated authorization before any production use.
- Test an ordinary case, an invalid input and an unsupported request. Inspect tool calls in ADK Web. Model prose may vary.
