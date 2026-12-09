# Agentic AI Architecture and Design Patterns

## Learning objective
Understand agents as controlled systems rather than magical autonomous chatbots.

## Topic inventory
1. LLM app versus agent versus workflow
2. ReAct and observe-think-act loops
3. Planning and task decomposition
4. Router, supervisor and specialist patterns
5. Reflection and critique loops
6. Bounded iteration and stopping conditions
7. Delegation and multi-agent coordination
8. Tool selection and policy constraints
9. Human-in-the-loop and approval design
10. Agent failure taxonomy and recovery
11. When deterministic workflows beat agents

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
A support workflow routes a request to billing or technical support using a deterministic rule; compare with model-based routing for ambiguous requests.

## Engineering use case
A research agent decomposes a request, gathers evidence, asks a reviewer to check citations and produces a report.

## Guided lab
Implement a bounded ReAct-style loop in plain Python before using a framework.

## Independent assignment
Compare a fixed workflow, single agent and multi-agent design on the same task set; measure completion, cost, latency and error rate.

## Mini-project
Research/analyst/reviewer agent workflow with stop conditions.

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
More agents do not automatically improve quality; define ownership, budgets, contracts and failure boundaries.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
