# A2A and Agent Interoperability

## Learning objective
Understand when independent agents need task-oriented communication across process or organizational boundaries.

## Topic inventory
1. Why agent-to-agent protocols exist
2. Agent identity and capability discovery
3. Agent cards and task lifecycle concepts
4. Messages, artifacts and status
5. Long-running tasks and streaming
6. A2A versus MCP: collaboration versus tool/context access
7. Authentication and trust between agents
8. Versioning and interoperability testing
9. When direct function calls are simpler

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
A local planner delegates a bounded task to a separate worker service and receives a task result.

## Engineering use case
A local operations agent delegates a report-generation task to a separately deployed specialist agent.

## Guided lab
Prototype two independent agent services with explicit task contracts; study an A2A implementation against the current specification.

## Independent assignment
Write an architecture decision record comparing direct API, MCP and A2A for three integration scenarios.

## Mini-project
Two-agent service interoperability demo.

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
Do not introduce A2A for agents that can be ordinary functions; validate identity, authorization and task ownership.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
