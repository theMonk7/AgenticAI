# Async, Concurrency and Event-Driven Programming

## Learning objective
Understand asynchronous execution and safe concurrency, which are essential for tool calls, streaming and realtime voice.

## Topic inventory
1. I/O-bound versus CPU-bound work
2. Event loop and cooperative scheduling
3. async/await and coroutine lifecycle
4. Tasks, TaskGroup and cancellation
5. async context managers and async iterators
6. Timeouts, semaphores and bounded concurrency
7. Thread/process pools and when to use them
8. Race conditions, shared state and backpressure
9. WebSockets and streaming events
10. Retries, exponential backoff, jitter and deadlines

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
Compare sequential and concurrent fetching of three simulated endpoints with measured elapsed time; demonstrate that async does not automatically speed up CPU-bound work.

## Engineering use case
A research agent calls three independent read-only tools concurrently, but limits concurrency, enforces deadlines and records partial failures.

## Guided lab
Implement an async fan-out/fan-in service with asyncio.TaskGroup, Semaphore, timeout and cancellation.

## Independent assignment
Build a concurrent API collector with max concurrency, per-call timeout, retry policy, cancellation and a structured result for partial success.

## Mini-project
Concurrent research tool runner with deterministic fake services and tests.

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
No unbounded task creation; cancellation is propagated; retries are limited and idempotency-aware; latency measured.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
