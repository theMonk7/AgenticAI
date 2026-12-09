# Python for AI Engineering

## Learning objective
Refresh intermediate Python and build the language fluency needed to understand AI frameworks rather than treating them as magic.

## Topic inventory
1. Python execution model, interpreter, modules, imports, packages and virtual environments
2. Built-in types, mutability, identity, equality, references and memory model
3. Lists, tuples, dicts, sets, comprehensions and practical complexity
4. Functions, scope, closures, lambda, *args/**kwargs and first-class functions
5. Iterators, generators, yield, lazy evaluation and streaming
6. Decorators and context managers
7. OOP, composition, inheritance, protocols and abstract interfaces
8. Dataclasses, enums, typing, generics and Pydantic introduction
9. Exceptions, custom exceptions and error boundaries
10. File I/O, pathlib, JSON, CSV and serialization
11. pytest, fixtures, parametrization, mocking and test design
12. Packaging, pyproject.toml, dependency pinning and reproducible environments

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
Use a shopping basket to demonstrate list/dict/set behavior, object identity, mutability, comprehensions and complexity. Use a generator to stream a large sequence without materializing it.

## Engineering use case
Parse a directory of MDM log files, normalize records into typed objects, stream them to an analyzer, and test malformed lines without crashing the entire batch.

## Guided lab
Implement a typed log parser with dataclasses or Pydantic, a generator-based reader, explicit parse errors and pytest coverage.

## Independent assignment
Implement a reusable event parser supporting JSONL input, malformed records, timestamps, optional fields and summary statistics. Include tests for empty files, invalid JSON, duplicate IDs and large input.

## Mini-project
Log ingestion CLI with typed domain models, streaming parser, test suite and README.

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
No global mutable state; clear interfaces; type hints; deterministic tests; bounded memory for streaming input.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
