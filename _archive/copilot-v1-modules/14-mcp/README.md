# Model Context Protocol (MCP)

## Learning objective
Expose tools and context through a standardized client/server protocol with proper security boundaries.

## Topic inventory
1. MCP architecture and lifecycle
2. Hosts, clients and servers
3. Tools, resources and prompts
4. Transport options and local stdio
5. Remote transports and authorization
6. Tool discovery and schemas
7. Server implementation in Python
8. Client integration with agents
9. Sampling and elicitation concepts where supported
10. Security, trust boundaries and consent
11. Protocol versioning and compatibility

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
Expose a calculator as an MCP tool; a client discovers its schema, calls it and receives structured content.

## Engineering use case
Expose read-only log search and approved remediation operations through an MCP server used by local agents.

## Guided lab
Build a local MCP server with two read-only tools and one approval-protected write tool.

## Independent assignment
Build an MCP client/server pair, test invalid arguments and unauthorized calls, and document transport and trust assumptions.

## Mini-project
MDM knowledge MCP server integrated into LangGraph.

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
MCP standardizes interaction, not trust. Treat servers and tool outputs as untrusted; apply auth, authorization and audit.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
