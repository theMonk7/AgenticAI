# LLM and Transformer Fundamentals

## Learning objective
Understand model behavior sufficiently to choose models, reason about context, latency, output quality and failure modes.

## Topic inventory
1. Tokenization and token budgets
2. Embeddings versus generated tokens
3. Transformer high-level architecture
4. Attention and context windows
5. Pretraining, instruction tuning and preference alignment
6. Inference and autoregressive generation
7. Temperature, top-p and sampling
8. Reasoning tokens and model latency trade-offs
9. Hallucination, uncertainty and calibration
10. Quantization, model size and local hardware constraints
11. Model selection and benchmarking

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
Estimate token budget for a prompt plus conversation history and compare the effect of reducing repeated context.

## Engineering use case
Choose a local model for log classification versus a hosted model for difficult root-cause analysis using a fixed evaluation set.

## Guided lab
Create a model comparison notebook/script measuring latency, output validity, task accuracy and approximate token usage.

## Independent assignment
Design a benchmark with at least 30 representative prompts; compare two local models and one hosted model on accuracy, latency, cost and structured-output validity.

## Mini-project
Model selection report and repeatable evaluation harness.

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
Do not infer model quality from parameter count alone; distinguish anecdotal examples from measured results.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
