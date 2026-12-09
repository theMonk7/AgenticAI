# Prompt Engineering, Context Engineering and Structured Outputs

## Learning objective
Design reliable model instructions and manage the information presented to the model.

## Topic inventory
1. Instruction hierarchy and prompt structure
2. Few-shot examples and contrastive examples
3. System/developer/user message roles
4. Context windows and token budgeting
5. Context selection, compression and summarization
6. Structured output schemas and validation
7. Constrained decoding concepts
8. Prompt templates and versioning
9. Prompt injection boundaries
10. Prompt testing and regression suites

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
Ask a model to extract a typed contact record from a short paragraph; validate missing fields and invalid values.

## Engineering use case
Convert an unstructured device incident description into a validated incident schema with severity, device ID, evidence and unknown fields.

## Guided lab
Build a prompt registry and structured extraction pipeline with schema validation and repair policy.

## Independent assignment
Create 20 test cases for an incident extractor, including ambiguous, adversarial, incomplete and contradictory input; report pass rate.

## Mini-project
Versioned incident extraction service with regression tests.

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
Treat model output as untrusted input; schema validity does not guarantee factual correctness.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
