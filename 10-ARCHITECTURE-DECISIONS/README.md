# 10 — Architecture decision records

Create one ADR for every important technology or design choice.

## ADR template

```markdown
# ADR-NNN: Title

- Status: Proposed / Accepted / Superseded
- Date:
- Context:
- Decision:
- Alternatives considered:
- Consequences:
- Security implications:
- Operational implications:
- Revisit when:
```

## Initial decisions to investigate (not blindly assume)

1. Local Ollama as default development model runtime.
2. Provider adapters for OpenAI and Gemini rather than provider-specific business logic.
3. LangGraph for explicit stateful orchestration; plain functions for simple deterministic tasks.
4. n8n for event/workflow integration; Python service for core business logic.
5. SQLite for early local prototypes; PostgreSQL when concurrency, multi-user access or operational requirements justify it.
6. Chroma/FAISS for learning; benchmark alternatives before production commitment.
7. Modular voice pipeline first, then evaluate realtime speech-to-speech.
8. MCP for standardized tool/context integration; A2A only where independent agents need protocol-level collaboration.
