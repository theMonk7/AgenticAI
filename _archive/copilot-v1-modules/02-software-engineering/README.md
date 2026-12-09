# Software Engineering Foundations for AI Systems

## Learning objective
Learn maintainable project architecture, contracts, configuration, dependency injection and integration boundaries.

## Topic inventory
1. Layered architecture and separation of concerns
2. Domain models versus transport schemas
3. Dependency injection and inversion of control
4. Protocols/interfaces and adapter pattern
5. Configuration, environment variables and secrets
6. Logging, structured logs and correlation IDs
7. HTTP, REST, status codes, retries and idempotency
8. Serialization and schema evolution
9. Database fundamentals and transactions
10. Git workflow, code review and CI basics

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
A payment-like service separates business rules from HTTP request parsing and database access; swap a fake repository for a real one without changing domain logic.

## Engineering use case
Define a provider-neutral LLM interface so Ollama, OpenAI and Gemini adapters can be switched without rewriting the application.

## Guided lab
Build a small service with domain, application, infrastructure and API layers; inject a fake repository in tests.

## Independent assignment
Refactor a tightly coupled script into testable modules with typed interfaces, config validation, structured logging and fake adapters.

## Mini-project
Provider adapter skeleton with mock provider and integration tests.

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
Business logic must not import vendor SDKs; secrets must not be hard-coded; tests must run without network access.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
