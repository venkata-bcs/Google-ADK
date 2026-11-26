# Google ADK MasterClass

Tinitiate AI | Beginner to production concepts | Python

Learn to build agents using Google Agent Development Kit, with simple examples, Markdown lessons, diagrams, exercises and solutions. This is a standalone course repository, inspired by the LangGraph MasterClass layout and mapped to the Tinitiate Google Gemini SDK roadmap.

## Beginner learning roadmap
Follow the [beginner-friendly roadmap](BEGINNER_ROADMAP.md) in learning order. The original module numbers and runnable examples are retained for compatibility.

## Start here
Basic Python is the only programming prerequisite. Use Python 3.12 and follow module 02 to install the pinned ADK 1.x teaching baseline. Model availability and API prices change; set `ADK_MODEL` to a supported Gemini model. ADK 2.x graph workflows are not the same API and are not required for this course.

## Learning Path
```mermaid
flowchart TD
    A[01–04 Beginner: first agent and tools] --> B[05–09 Intermediate: state and workflows]
    B --> C[10–15 Advanced: RAG, integration and safety]
    C --> D[16–20 Testing, deployment and projects]
```

## Contents
- [01. Introduction to AI Agents and Google ADK](01-introduction/md/introduction.md)
- [02. Installation and Environment Setup](02-getting-started/md/getting_started.md)
- [03. ADK Core Concepts and Your First Agent](03-adk-core-concepts/md/adk_core_concepts.md)
- [04. Function Calling and Tools](04-function-calling-and-tools/md/function_calling_and_tools.md)
- [05. Sessions, State and Data Management](05-sessions-and-state/md/sessions_and_state.md)
- [06. Memory and Persistence](06-memory-and-persistence/md/memory_and_persistence.md)
- [07. Workflow Agents and Control Flow](07-workflow-agents/md/workflow_agents.md)
- [08. Multi-Agent Orchestration](08-multi-agent-orchestration/md/multi_agent_orchestration.md)
- [09. Structured Output and Streaming](09-structured-output-and-streaming/md/structured_output_and_streaming.md)
- [10. Retrieval-Augmented Generation (RAG)](10-retrieval-augmented-generation/md/retrieval_augmented_generation.md)
- [11. MCP and A2A Integration](11-mcp-and-a2a/md/mcp_and_a2a.md)
- [12. Context Engineering](12-context-engineering/md/context_engineering.md)
- [13. Human-in-the-Loop](13-human-in-the-loop/md/human_in_the_loop.md)
- [14. Callbacks, Plugins and Guardrails](14-callbacks-and-guardrails/md/callbacks_and_guardrails.md)
- [15. Errors, Retries and Limits](15-errors-and-reliability/md/errors_and_reliability.md)
- [16. Testing and Evaluation](16-testing-and-evaluation/md/testing_and_evaluation.md)
- [17. Debugging, Auditing and Tracing](17-debugging-auditing-and-tracing/md/debugging_auditing_and_tracing.md)
- [18. Deployment and Agent Runtime](18-deployment-and-runtime/md/deployment_and_runtime.md)
- [19. LLMOps, Security and Cost Management](19-llmops-security-and-cost/md/llmops_security_and_cost.md)
- [20. Real-World Projects](20-real-world-projects/md/real_world_projects.md)

## Run a live agent
Copy `.env.example` to `.env`, fill in your own credentials, then copy the file into the specific app directory (for example `apps/greeter/.env`). Run `adk run apps/greeter` or `adk web apps`. Run from the repository root. Do not commit keys. Live model calls may cost money. `apps/greeter/run_agent.py` shows direct Runner usage and reads the root `.env`.

## Practice and verification
Each module includes a completed Markdown lesson, Python demonstration, one intentional exercise starter and a separate solution. Run `python tests/check_course.py` for syntax, links and offline solution smoke tests. Run `python tests/check_course.py --adk` after dependency installation for additional no-model-call demo checks. Live model integration, remote A2A, managed services and cloud deployment require separate verification.

## Additional resources
- [Project catalog](projects/README.md)
- [Evaluation cases](evaluation/cases.md)
- [Roadmap coverage](ROADMAP_COVERAGE.md)
- [Verification status](VERIFICATION.md)
- [LangGraph reference](https://github.com/venkata-bcs/langgraph-masterclass)
- [Tinitiate Gemini SDK roadmap](https://github.com/tinitiateaiprime/tinitiateaiwebsite/blob/main/public/masterclasses/ai/google-gemini-sdk/index.html)
- [ADK documentation](https://google.github.io/adk-docs/)
