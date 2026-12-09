# n8n and Event-Driven Automation

## Learning objective
Build observable, retryable automations that connect AI agents to real systems.

## Topic inventory
1. Workflow model, nodes and execution data
2. Triggers, schedules and webhooks
3. HTTP/API integrations and credentials
4. Expressions and data transformation
5. AI Agent nodes and model connections
6. Calling custom FastAPI tools
7. Queues, concurrency and execution limits
8. Idempotency and duplicate event handling
9. Retries, error workflows and dead-letter patterns
10. Human approval and notification
11. Self-hosting, backup and upgrade strategy

## Required explanation for every topic
For each numbered topic, the lesson author must deliver:
1. Definition and intuitive mental model.
2. Why it exists and the engineering problem it solves.
3. Internal mechanics and execution/data flow.
4. When to use it, when not to use it, and alternatives.
5. **Generic example:** small, self-contained, with concrete input and expected output.
6. **Engineering example:** applied to an AI assistant, RAG pipeline, agent, voice system or automation.
7. Edge cases, failure modes, debugging and performance considerations.
8. Security/privacy implications.
9. Guided lab, independent assignment and assessment questions.

## Generic example
A webhook receives an order event, validates it and writes a deterministic record.

## Engineering use case
A new incident event triggers log retrieval, an AI summary, a human review task and a notification.

## Guided lab
Build an n8n workflow calling a local FastAPI endpoint and recording execution outcomes.

## Independent assignment
Create a workflow with webhook trigger, validation, agent call, approval, retry, error branch and idempotency key.

## Mini-project
Local automation hub connected to the voice assistant and LangGraph service.

## Completion and code-review checklist
- [ ] Can explain the concept without relying on framework jargon.
- [ ] Can implement the generic example from a blank file.
- [ ] Can explain each important line and data transformation.
- [ ] Can implement the engineering example with typed contracts.
- [ ] Has tests for happy path, invalid input, boundary conditions and failure.
- [ ] Has measured or reasoned about complexity, latency or resource use where applicable.
- [ ] Has considered security and privacy.
- [ ] Has documented setup, run instructions and trade-offs.

## Quality gate
Keep secrets in credentials; protect webhooks; prevent duplicate side effects; monitor failed executions.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
