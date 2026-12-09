# Agent Memory, State and Personalization

## Learning objective
Design explicit, inspectable memory rather than stuffing entire conversations into prompts.

## Topic inventory
1. Conversation history versus state versus memory
2. Thread-scoped short-term memory
3. Cross-session long-term memory
4. Profile/preferences and user-controlled facts
5. Summarization and compaction
6. Memory retrieval and relevance
7. Memory write policies and provenance
8. Deletion, retention and privacy
9. State migrations and schema versioning
10. Memory poisoning and untrusted content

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
Store a user's preferred output format as a typed preference and retrieve it in a later session.

## Engineering use case
A personal assistant remembers approved preferences but does not treat arbitrary quoted email text as instructions or durable user facts.

## Guided lab
Implement a memory store with provenance, timestamps, confidence, user consent and deletion.

## Independent assignment
Design and test memory write/read/update/delete flows, including conflicting facts, stale preferences and malicious injected text.

## Mini-project
User-controlled preference memory service integrated with LangGraph.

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
Memory is not a transcript dump; minimize data, make provenance visible and support correction/deletion.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
