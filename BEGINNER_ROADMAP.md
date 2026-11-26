# Google Gemini SDK & ADK — AI Agent Development Roadmap

Learn the plain-English concept first, then the professional term. Basic Python is assumed for the coding labs. Cloud examples may require billing and configuration. The existing pinned ADK 1.18.0 examples are unchanged; newer APIs must be checked separately.

## Understand the Basics

- [Introduction and AI foundations](01-introduction/md/beginner_foundations.md)

## Build Your First AI Agent

### [Getting Started with Google Gemini and ADK](02-getting-started/md/roadmap_setup.md)
*Setup, Models & Credentials*
Install the Python toolkits. Learn how an API key or Google Cloud identity lets your program contact Gemini. Make your first request and read the answer.
Practice: Send a greeting to Gemini.

### [Understanding How AI Agents Work](03-adk-core-concepts/md/roadmap_anatomy.md)
*Harness, Runtime & Sandbox*
An agent combines a model, instructions and tools. A harness supports the agent; a runtime runs it; a sandbox restricts code execution. Use the local ADK web interface to inspect each step.
Practice: Build a greeting assistant and inspect the steps.

### [How to Start, Run and Stop an Agent](03-adk-core-concepts/md/roadmap_lifecycle.md)
*Calling, Starting & Stopping*
Create a conversation, send a request and read the events as work happens. Recognize the final answer, limit model calls and stop repeating workflows.
Practice: Send a greeting, inspect events and find the final response.

## Make Agents Perform Tasks

### [Giving AI Agents Tools to Perform Tasks](04-function-calling-and-tools/md/roadmap_tools.md)
*Function Calling & Tools*
Let a model request a Python function such as a price lookup. Compare automatic and manual execution. Request answers in a predictable format using a schema.
Practice: Look up a product price from a Python dictionary.

### [Connecting Agents to External Tools and Applications](11-mcp-and-a2a/md/roadmap_mcp.md)
*Model Context Protocol (MCP)*
Use a standard connection to discover and call tools provided by another program. Connect locally or over HTTP and allow only the tools the agent needs.
Practice: Connect to a local tool server that returns a product price.

## Give Agents Memory and Knowledge

### [How Agents Store and Use Information](05-sessions-and-state/md/roadmap_state.md)
*State & Data Management*
Keep working information as named values, such as a customer name or order total. Learn which values belong to a conversation, a user, the application or a single run.
Practice: Remember the current shopping cart total.

### [How Agents Remember Information](06-memory-and-persistence/md/roadmap_memory.md)
*Memory & Persistence*
Save conversations in memory or a database. Retrieve useful facts across conversations with a memory service. Saving a session is different from retrieving long-term memories.
Practice: Remember a returning customer’s preferred language.

### [Providing Instructions, Knowledge and Tools to Agents](12-context-engineering/md/roadmap_context.md)
*Context Engineering*
Give the model relevant instructions, facts and tool descriptions. Files named skills.md, memory.md and tools.md are organizational conventions unless your application explicitly loads them.
Practice: Load a help desk instruction file explicitly.

### [Teaching Agents to Find Answers in Documents](10-retrieval-augmented-generation/md/roadmap_rag.md)
*Retrieval-Augmented Generation (RAG)*
Find relevant document passages before generating an answer. Explore managed file search and cloud retrieval. Web search grounding is a separate way to find current public information.
Practice: Answer a question using a local refund policy.

## Build Intelligent Agent Workflows

### [How Agents Decide What to Do Next](07-workflow-agents/md/roadmap_edges.md)
*Routing & Control Flow*
Run tasks in order, at the same time, or repeatedly. Let a model choose another agent when needed. Graph edges connect steps in graph workflows; ADK 1.x workflow agents use their own structure.
Practice: Prepare an order, calculate its price and issue a receipt.

### [Making Multiple AI Agents Work Together](08-multi-agent-orchestration/md/roadmap_multi.md)
*Multi-Agent Orchestration*
Use a coordinator to delegate tasks to specialists. Call an agent as a tool or follow a fixed workflow. A2A connects independent agents across applications.
Practice: Let a coordinator delegate billing and technical questions.

## Make Agents Safe and Reliable

### [Handling Errors and Failed Tasks](15-errors-and-reliability/md/roadmap_errors.md)
*Errors, Retries & Limits*
Recognize service errors, retry temporary failures with a limit, and handle answers stopped by length or safety restrictions.
Practice: Simulate a temporary service outage without making an API request.

### [Getting Human Approval Before Taking Action](13-human-in-the-loop/md/roadmap_hitl.md)
*Human-in-the-Loop (HITL)*
Pause sensitive actions until a person approves or rejects them. Learn how a long-running task can return a result later.
Practice: Require approval before placing a mock order.

### [Making AI Agents Safe and Reliable](14-callbacks-and-guardrails/md/roadmap_safety.md)
*Guardrails & Safety*
Check requests, tool inputs and model answers using callbacks and safety filters. Restrict actions independently of model instructions; explore cloud screening with Model Armor.
Practice: Reject an invalid order quantity before a tool runs.

### [Checking Whether Agents Work Correctly](16-testing-and-evaluation/md/roadmap_evaluation.md)
*Testing & Evaluation*
Test ordinary code without model calls. Compare agent answers and the tools used against expected results. Use repeatable evaluation cases.
Practice: Compare an agent response with an expected answer.

### [Tracking and Understanding Agent Activities](17-debugging-auditing-and-tracing/md/roadmap_tracing.md)
*Auditing & Tracing*
Record what happened and follow the sequence of model and tool calls. Learn events, timing spans and cloud tracing without logging secrets.
Practice: Follow a mock order through a sequence of recorded events.

## Deploy and Manage Agents

### [Deploying and Managing AI Applications](18-deployment-and-runtime/md/roadmap_deployment.md)
*MLOps, LLMOps & Edge Deployment*
Run an agent locally or host it in the cloud. Learn automated testing, monitoring and version control. Explore on-device models separately from cloud deployment.
Practice: Run a local agent service before considering cloud hosting.

### [Protecting Data, Managing Access and Controlling Costs](19-llmops-security-and-cost/md/roadmap_security.md)
*Security, Identity & Cost*
Restrict access using cloud identities and permissions. Protect data with encryption and service boundaries. Track tokens, reuse context where supported and configure model-specific reasoning limits.
Practice: Count request usage and restrict access to a mock resource.

## Advanced AI and Real-World Projects

### [Training and Improving AI Models](19-llmops-security-and-cost/md/roadmap_tuning.md)
*LLM Training & Tuning*
Building agents normally uses an existing model. Learn prompt improvement, fine-tuning with examples, preference tuning, distillation and efficient adaptation of open models.
Practice: Compare a clear prompt with an ambiguous one before considering training.

- [Real-world projects](20-real-world-projects/md/real_world_projects.md)
- [Original website roadmap](https://github.com/tinitiateaiprime/tinitiateaiwebsite/blob/main/public/masterclasses/ai/google-gemini-sdk/index.html)
