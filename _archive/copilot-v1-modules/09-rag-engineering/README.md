# RAG Engineering and Evaluation

## Learning objective
Build robust retrieval-augmented generation, from ingestion to grounded answer evaluation.

## Topic inventory
1. RAG architecture and data flow
2. Document loaders and parsing quality
3. Chunking strategies and structure-aware splitting
4. Metadata and access-control filtering
5. Retrieval top-k and query transformation
6. Hybrid search and reranking
7. Multi-query and contextual retrieval
8. Citations and evidence attribution
9. Graph and multimodal RAG concepts
10. RAG evaluation: retrieval and answer metrics
11. Freshness, deletion and re-indexing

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
Answer questions over a small handbook and show exactly which passages support the answer.

## Engineering use case
Retrieve device logs and internal troubleshooting documentation, cite evidence, and explicitly say when evidence is insufficient.

## Guided lab
Build ingestion, indexing, retrieval, reranking and answer generation as independently testable stages.

## Independent assignment
Create a 40-question evaluation set; measure retrieval Recall@k, citation correctness, answer faithfulness and abstention quality.

## Mini-project
Document intelligence assistant with source citations and evaluation report.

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
RAG does not eliminate hallucination; retrieved documents can be stale, malicious or irrelevant.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
