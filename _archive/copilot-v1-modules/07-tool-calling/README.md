# Tool and Function Calling

## Learning objective
Build a safe bridge between model decisions and real application capabilities.

## Topic inventory
1. Tool calling mental model and control loop
2. JSON Schema tool definitions
3. Argument parsing and validation
4. Tool registry and dispatch
5. Read-only versus side-effecting tools
6. Authorization and least privilege
7. Idempotency and duplicate calls
8. Approval gates and confirmation
9. Tool result formatting and error returns
10. Timeouts, retries, rate limits and audit logs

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
A model requests get_weather(location); application validates arguments, executes a deterministic function and returns the result.

## Engineering use case
An assistant can query calendar-like local data but must ask for confirmation before creating, deleting or sending anything.

## Guided lab
Implement a typed tool registry with allowlisted tools, validation, permission checks and audit events.

## Independent assignment
Build five tools (two read-only, two reversible write operations, one high-impact action) and enforce different approval policies.

## Mini-project
Safe tool execution engine reusable by LangChain, LangGraph, OpenAI and Gemini.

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
The model proposes actions; application code authorizes and executes them. Never grant arbitrary shell, filesystem or network access.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
