# Evaluation, Testing and Observability

## Learning objective
Measure system quality and diagnose failures across model calls, tools, graphs and workflows.

## Topic inventory
1. Unit, integration and end-to-end testing
2. Golden datasets and regression evaluation
3. LLM-as-judge limitations and human review
4. Task success and tool correctness
5. RAG retrieval and faithfulness metrics
6. Agent trajectory and tool-use evaluation
7. Latency, cost and token accounting
8. Tracing, spans and correlation IDs
9. Structured logs and metrics
10. Production feedback and drift monitoring
11. Prompt/model/version tracking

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
Run a fixed classifier test set and compute accuracy, precision, recall and confusion matrix.

## Engineering use case
Trace one voice request from audio ingress through model call, tool execution, graph checkpoint and spoken response.

## Guided lab
Add trace IDs and structured events to the agent; create a small evaluation dataset and CI regression test.

## Independent assignment
Build an evaluation report with task success, schema validity, retrieval recall, tool correctness, latency and cost.

## Mini-project
Local AI evaluation and observability dashboard.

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
A fluent answer is not proof of task success; measure outcome and safety separately.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
