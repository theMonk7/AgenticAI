# Backend, Local Deployment and Operations

## Learning objective
Package and operate AI systems reproducibly on a Mac, with a path to cloud deployment later.

## Topic inventory
1. FastAPI routes, dependencies and lifespan
2. Pydantic request/response contracts
3. Streaming HTTP and WebSockets
4. Authentication and authorization
5. SQLite/PostgreSQL and migrations
6. Redis/queue concepts where justified
7. Docker images and Compose
8. Volumes, networking and health checks
9. Configuration and secrets
10. Local observability stack
11. CI with GitHub Actions
12. Backups, restore and upgrade strategy
13. Performance profiling and resource budgets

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
Expose a typed calculator endpoint and test validation errors and health checks.

## Engineering use case
Deploy API, agent worker, local database, vector store, Ollama and n8n with a reproducible Compose stack.

## Guided lab
Containerize one service and run integration tests against local dependencies.

## Independent assignment
Create a complete local deployment with health checks, persistent volumes, non-root containers, secret configuration and documented restore procedure.

## Mini-project
Local Agent Platform v1.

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
Do not expose admin ports publicly; pin images; persist state; test backup/restore; document hardware constraints.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
