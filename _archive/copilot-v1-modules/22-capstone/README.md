# Capstone: Voice-First Personal Agent Platform

## Learning objective
Integrate the course into a useful personal assistant that can understand requests, use tools, remember approved preferences and run automations safely.

## Topic inventory
1. Product requirements and user stories
2. System architecture and bounded contexts
3. Voice ingress, VAD, STT and realtime interaction
4. Intent understanding and clarification
5. Model routing across Ollama, OpenAI and Gemini
6. Tool registry and permission policy
7. LangGraph orchestration and durable state
8. MCP tool integrations
9. n8n event workflows
10. Memory and user settings
11. Approval and confirmation UX
12. Evaluation, security and deployment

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
A voice request is transformed into a typed intent, validated, routed to a capability and returned with a result.

## Engineering use case
'Summarize today's tasks', 'search my project notes', 'create a draft', 'run my local log analysis' and 'start the weekly report workflow'—with permission boundaries and confirmations.

## Guided lab
Build one vertical slice end-to-end before adding capabilities.

## Independent assignment
Ship at least three capabilities, one approval-gated action, one persistent memory feature, one n8n automation and a full trace/evaluation path.

## Mini-project
Voice-first Personal Agent Platform.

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
Acceptance tests, threat model, latency budget, cost controls, logs/traces, recovery, backup and user documentation are mandatory.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
