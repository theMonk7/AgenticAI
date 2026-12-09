# 06 · Tools and technology stack (verified 2026-12-09)

> **Rule #1 of this course:** model IDs and SDK surfaces change every few months. Never hardcode a model ID in code. Put it in `models.yaml`/`.env` and read it through the LLM gateway (`tpl-llm-gateway`). Re-verify this page at the start of each phase.

Legend: ✅ checked against official docs on 2026-12-09 · ⚠️ from secondary sources, verify before relying on it.

## Model providers

### OpenAI (API key from platform.openai.com, separate from ChatGPT subscription)

- ✅ **Current model lineup** (developers.openai.com/api/docs/models): `gpt-6.2-astra` (flagship, complex reasoning/coding), `gpt-6.2-sol` (balanced default for agents), `gpt-6.1-terra` (fast, visual reasoning, computer use), `gpt-6-luna` (cheapest, high-volume). Reasoning effort levels run from `none`/`low` up to `max`. Built-in tools: function calling, web search, file search, computer use.
- **Responses API** is the primary API for new work (stateful via `previous_response_id`/Conversations, streaming, built-in tools, background mode). Chat Completions is legacy-but-supported.
- **OpenAI Agents SDK** (`openai-agents`) uses the Responses API by default. ⚠️ Python ~0.24 (Nov 2026).
- ⚠️ A hosted **Agents API** (beta since Sept 2026) runs the agent loop server-side. ⚠️ AgentKit's **Agent Builder** was reported scheduled for shutdown on 2026-11-30, while ChatKit remains. Verify before using either.

### Google Gemini (API key from aistudio.google.com, separate from Google AI subscription)

- ✅ **Interactions API** is GA (June 2026) and recommended for all new projects. `generateContent` is legacy but supported. Python SDK: `google-genai` **≥ 2.3.0**, `client.interactions.create(model=..., input=...)`, server-side state through `previous_interaction_id`, `store=false` to opt out of storage (retention is 55 days on paid tier, 1 day on free tier), and `background=true` for long tasks.
- ✅ **Models** (ai.google.dev/gemini-api/docs/models): Gemini 4 family `gemini-4-carbon` (strongest reasoning), `gemini-4-neon` (frontier and fast), `gemini-4-hydrogen` (efficient everyday/agentic); `gemini-4-argon` is deprecated, with selection ending 2026-12-15 and requests routing to carbon. `gemini-3.8-flash` (used in the official examples), `gemini-3.5-flash-lite`. Realtime: `gemini-4-live`. Embeddings: `gemini-embedding-2` (multimodal) and `gemini-embedding-001`. Managed agents: Deep Research and Antigravity (sandboxed general agent).
- Tools: Google Search grounding, URL context, code execution, computer use, File Search (hosted RAG), function calling, MCP (remote MCP limited on some models).
- **Google ADK** (Agent Development Kit) supports the Interactions API.

### Ollama (optional, local)

Local models for offline/private labs and cost-free iteration (e.g. Gemma 4 family). Exposes an OpenAI-compatible endpoint, so the same gateway works.

## Agent frameworks and SDKs

| Tool | Status | Use for |
|---|---|---|
| **LangGraph** | ⚠️ 1.2.x (1.2.25 on 2026-12-03) | Stateful, durable, HITL agent graphs: the course's main orchestration tool |
| **LangChain** | ⚠️ 1.4–1.5 | `create_agent`, middleware, model/tool integrations (built on LangGraph) |
| **Deep Agents** (`deepagents`) | ⚠️ | Planning + virtual filesystem + subagents harness |
| **LangSmith** | ✅ active | Tracing, evals, deployment of LangGraph agents |
| OpenAI Agents SDK | ⚠️ ~0.24 | Lightweight agents/handoffs/guardrails on OpenAI |
| Google ADK | ✅ active | Gemini-native agents, managed agents |
| Pydantic AI | active | Type-safe agents, great with structured output |
| CrewAI / Microsoft Agent Framework / LlamaIndex / DSPy | active | Compared in module 18 |

## Protocols

- ✅ **MCP**: latest spec **2026-07-28**. The core is now **stateless**, with no initialize handshake and per-request capability negotiation. Features: tools, resources, prompts, elicitation. Extensions: **Tasks** (long-running), **MCP Apps** (inline UI), **Skills over MCP**. Governed by the Agentic AI Foundation (Linux Foundation) since Dec 2025.
- ⚠️ **A2A**: v1.0 (Apr 2026), Linux Foundation project. Agent cards, tasks, artifacts, streaming.
- **Agent Skills** and **AGENTS.md**: open conventions for packaging agent instructions.

## Automation

- ⚠️ **n8n 2.x** (2.44 seen Oct 2026): AI Agent node, native MCP connections for agents, Python code tool, queue mode. Self-host with Docker.
- Python: APScheduler, arq/Celery, **Temporal** (durable execution, with OpenAI Agents SDK and Gemini integrations), DBOS, Inngest, Prefect.
- Browser: Playwright (+ Playwright MCP), browser-use, provider computer-use tools.

## RAG and data

pgvector (default), Qdrant, Chroma, LanceDB · Docling / Unstructured for parsing · BM25 + dense hybrid · cross-encoder rerankers · Ragas for RAG evals · hosted options: OpenAI file search, Gemini File Search.

## Production

FastAPI + SSE · Postgres/Redis · Docker Compose · GitHub Actions · OpenTelemetry GenAI conventions · LangSmith / Langfuse / Phoenix · DeepEval / promptfoo · Guardrails AI / NeMo Guardrails / Llama Guard / Presidio · OWASP LLM Top 10 + agentic threats.

## Python toolchain

Python 3.12/3.13 · **uv** (envs + deps + running) · **ruff** (lint/format) · pyright or mypy · pytest (+ pytest-asyncio) · pydantic v2 + pydantic-settings · httpx · tenacity · typer · rich.

## Environment variables (`.env`, never committed)

```dotenv
OPENAI_API_KEY=
GEMINI_API_KEY=
OLLAMA_BASE_URL=http://localhost:11434   # optional
DEFAULT_PROVIDER=openai                   # openai | gemini | ollama
MODEL_CONFIG=config/models.yaml           # model IDs live here, not in code
LOG_LEVEL=INFO
DATABASE_URL=postgresql://localhost/agentic   # sqlite:///./dev.db early on
LANGSMITH_API_KEY=                         # optional, from module 13
```

## Sources (checked 2026-12-09)

- [OpenAI models](https://developers.openai.com/api/docs/models)
- [Gemini models](https://ai.google.dev/gemini-api/docs/models)
- [Gemini Interactions API](https://ai.google.dev/gemini-api/docs/interactions-overview)
- [MCP specification (latest)](https://modelcontextprotocol.io/specification/latest)
- ⚠️ Secondary: [LangGraph releases](https://releases.sh/langchain/langgraph), [OpenAI Agents SDK models](https://openai.github.io/openai-agents-python/models/), [n8n release notes](https://docs.n8n.io/release-notes), [A2A (Wikipedia)](https://en.wikipedia.org/wiki/Agent2Agent)
