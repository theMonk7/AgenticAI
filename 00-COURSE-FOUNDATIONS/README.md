# 00 — Course foundations

## Mission

Build engineering competence, not framework familiarity. A successful learner can explain a system, implement it without blindly copying a tutorial, test its failure cases, and operate it safely.

## The course's four example layers

- **Generic concept example:** the smallest example that makes one principle obvious.
- **Engineering use-case example:** a realistic example from an AI product (for example, a device-log assistant).
- **Integration example:** how the concept composes with other modules.
- **Production example:** how it behaves under latency, concurrency, failures, permissions, costs and monitoring.

## Cumulative products

1. Local LLM workbench — model adapter, chat, streaming, structured output.
2. Knowledge assistant — ingestion, chunking, indexing, retrieval, citations and evaluation.
3. Tool-using assistant — typed tools, validation, approvals and audit log.
4. LangGraph operations agent — state, durable execution, checkpoints, recovery and human approval.
5. Voice personal assistant — speech input/output, barge-in, tool execution and spoken confirmation.
6. n8n automation suite — triggers, event processing, retries and human escalation.
7. Production local platform — FastAPI, Docker Compose, persistence, metrics, tracing, tests and security.
8. Final capstone — a configurable personal operations agent combining voice, tools, memory, workflows and safe automation.

## Engineering quality gates

A project is not considered complete merely because its happy path works. It must include:
- Typed input/output contracts.
- Unit tests and integration tests.
- At least one negative-path test per important operation.
- Structured logs and correlation IDs.
- Explicit timeouts and bounded retries.
- Permission checks for side-effecting tools.
- Human approval for high-impact actions.
- Secret handling and documented configuration.
- A reproducible local run procedure.
- A README explaining architecture and trade-offs.

## Course versioning

The curriculum is stable at the module level. Libraries, SDK syntax, model names, APIs, and protocol specifications change. Before each implementation sprint, verify the current official docs and pin compatible dependency versions. Record the date and versions used in each project.
