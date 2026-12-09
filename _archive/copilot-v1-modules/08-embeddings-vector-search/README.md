# Embeddings and Vector Search

## Learning objective
Understand semantic representation and retrieval primitives before building RAG.

## Topic inventory
1. What embeddings represent and do not represent
2. Cosine similarity, dot product and distance
3. Normalization and dimensionality
4. Embedding model selection
5. Chunk size and overlap
6. Vector indexes and approximate nearest neighbors
7. Metadata filters
8. Vector database persistence
9. Hybrid keyword and vector search
10. Embedding versioning and re-indexing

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
Represent a handful of short sentences as vectors and rank nearest neighbors; explain why semantic similarity is not factual verification.

## Engineering use case
Retrieve MDM troubleshooting passages for a query even when the wording differs from the source document.

## Guided lab
Create a local embedding and Chroma/FAISS retrieval experiment with labeled queries.

## Independent assignment
Compare two embedding models and multiple chunk sizes on a small labeled corpus; measure Recall@k and inspect failure cases.

## Mini-project
Local semantic search service with metadata filters and index rebuild command.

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
Use compatible embedding models for indexing and querying; record model/version/dimension; evaluate retrieval, not just subjective examples.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
