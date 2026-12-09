# 02 — Interactive learning contract

## Lesson format

Every lesson must include:

### A. Concept
- Formal definition.
- Intuitive mental model.
- Terminology and assumptions.
- What problem it solves.
- What it does not solve.

### B. Why and when
- Why the technique was invented or adopted.
- When it is appropriate.
- When it is an anti-pattern.
- Alternatives and trade-offs.

### C. Generic example
Use small, transparent data. Show input, execution, output and explanation. The example should teach the concept without unrelated framework complexity.

### D. AI engineering example
Apply the same idea to an actual system: chat, RAG, agent tool, voice interaction, automation or deployment. Show data contracts and expected behavior.

### E. Implementation
- Runnable code, complete imports and setup.
- Explain important lines and control flow.
- Avoid unexplained magic.
- Pin versions when API compatibility matters.

### F. Quality
- Edge cases and failure modes.
- Unit and integration tests.
- Complexity, latency and resource use where relevant.
- Security and privacy implications.

### G. Practice
- Guided lab.
- Independent assignment.
- Mini-project.
- Quiz and interview-style questions.
- Rubric and review.

## Interaction rules

- Keep the agreed syllabus intact; adapt pace, not scope.
- Do not move to a new major module until its gate is passed or the learner explicitly asks to proceed.
- Ask the learner to attempt assignments before revealing complete solutions.
- Review submitted code like a production pull request: correctness, readability, typing, tests, complexity, security and maintainability.
- When an API/library changes, explain the version and migration impact; do not silently replace the agreed architecture.
- Maintain a progress log with completed lessons, test results, blockers and next action.

## Assessment rubric (100 points)

- Conceptual accuracy: 20
- Correct implementation: 20
- Tests and edge cases: 15
- Error handling and resilience: 10
- Security and permissions: 10
- Design and maintainability: 10
- Explanation and trade-offs: 10
- Reproducibility/documentation: 5

A pass is 80/100, with no critical security or data-loss failure.

## Reusability rule (added in v2)

Every lesson ends with a **Reusable pattern** section: the interface or recipe to remember, and which `12-TEMPLATES-TOOLKIT/` template it feeds. The goal is that you can rebuild the idea in a new system without this course, not that you can copy-paste a snippet.

## Files in this folder

- [`LESSON-TEMPLATE.md`](LESSON-TEMPLATE.md): the structure every lesson file follows.
- [`DATA-FORMAT.md`](DATA-FORMAT.md): JSON conventions the dashboard reads (module.json, progress.json, template.json).
