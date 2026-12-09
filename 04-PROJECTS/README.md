# 04 — Project portfolio

Projects are cumulative. Each project should have its own source directory, tests, `.env.example`, architecture note and README when implementation begins.

## Project 1 — Local LLM Workbench
- Provider adapters: Ollama, OpenAI, Gemini.
- Text generation, streaming, structured output and usage metadata.
- Provider capability matrix and safe fallback.
- Tests with mocked providers.

## Project 2 — Document Intelligence Assistant
- PDF/Markdown ingestion.
- Chunking, metadata, embeddings and vector index.
- Retrieval, reranking and citations.
- Evaluation set and retrieval/answer metrics.

## Project 3 — Safe Tool-Using Assistant
- Typed tool schemas and registry.
- Read-only and side-effecting capability classes.
- Permission checks, approval and audit records.
- Idempotency, timeouts and bounded retries.

## Project 4 — LangGraph Operations Agent
- Typed state and graph nodes.
- Conditional routing and parallel branches.
- Persistence, checkpointing and resume.
- Human interrupts and safe side effects.

## Project 5 — Voice Personal Assistant
- Microphone capture and playback.
- Push-to-talk baseline, then streaming.
- STT/TTS or speech-to-speech adapter.
- VAD, endpointing, interruption and cancellation.
- Tool execution, confirmation and spoken results.

## Project 6 — n8n Automation Hub
- Webhook and scheduled triggers.
- Local FastAPI integration.
- Error branch, retries, idempotency and approval.
- Execution monitoring and backup.

## Project 7 — MDM Log Intelligence
- Log parser and event normalization.
- RAG over approved documentation.
- Anomaly detection and evidence-backed diagnosis.
- Human-approved remediation suggestions.
- Report generation and audit trail.

## Final capstone — Voice-First Personal Agent Platform
Must integrate at least:
- Voice interface.
- Model router (Ollama + at least one hosted API; compare OpenAI and Gemini).
- At least three tools.
- LangGraph stateful orchestration.
- MCP server/client integration.
- One n8n automation.
- Persistent, user-controlled memory.
- Approval for consequential actions.
- Evaluation dataset and traceability.
- Local Docker Compose deployment.
- Threat model, backup/restore and operational documentation.

## Project acceptance template
- Problem and users:
- Non-goals:
- Architecture diagram:
- Data contracts:
- Tool permissions:
- Failure modes:
- Tests and evaluation:
- Latency/cost budget:
- Security review:
- Runbook:
- Demo script:
