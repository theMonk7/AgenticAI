# 01 · Master roadmap (v2)

Beginner to Expert in 10 phases. Each module ends with a **quality gate**. Don't move on until you pass it; the dashboard shows where you are.

Full topic list: [`SYLLABUS.md`](SYLLABUS.md) (generated from `module.json`).

## The learning path at a glance

```
Phase 0  Setup ─► Phase 1  Python & Eng ─► Phase 2  LLM Foundations ─► Phase 3  Retrieval
                                                     │
                                                     ▼
Phase 5  Protocols ◄── Phase 4  Agents & Frameworks (from-scratch → LangChain → LangGraph → multi-agent → SDKs)
    │
    ▼
Phase 6  Automation & Personal Agents ─► Phase 7  Multimodal & Voice ─► Phase 8  Production ─► Phase 9  Capstone
```

## Phases, modules and levels

| Phase | Level | Weeks* | Modules | You can build after this phase |
|---|---|---|---|---|
| 0 Orientation & Setup | Beginner | 0 | 00 | A reproducible repo, working OpenAI + Gemini keys, the dashboard live |
| 1 Python & Engineering | Beginner | 1–3 | 01 Python for AI · 02 Software engineering · 03 Async | Typed, tested, async Python services |
| 2 LLM Foundations | Beginner | 4–7 | 04 LLM fundamentals · 05 Providers & APIs · 06 Prompt/context engineering · 07 Structured outputs · 08 Tool calling | A provider-neutral LLM gateway, extractors, tool-using assistants |
| 3 Knowledge & Retrieval | Intermediate→Advanced | 8–10 | 09 Embeddings & vector search · 10 RAG · 11 Advanced/agentic RAG | A cited knowledge assistant over your docs |
| 4 Agents & Frameworks | Intermediate→Advanced | 11–17 | 12 Agent patterns from scratch · 13 LangChain · 14 LangGraph core · 15 LangGraph advanced · 16 Memory · 17 Multi-agent · 18 SDK landscape | Durable, stateful, human-in-the-loop agents in any framework |
| 5 Protocols | Advanced | 18–19 | 19 MCP · 20 A2A & interop | MCP servers/clients, A2A agents |
| 6 Automation & Personal Agents | Intermediate→Advanced | 20–23 | 21 n8n · 22 Python automation & durable workflows · 23 Browser/computer-use · 24 Personal agents | Scheduled/event-driven agents wired to Gmail, Calendar, Slack/Telegram, the web |
| 7 Multimodal & Voice | Advanced | 24–25 | 25 Multimodal · 26 Voice agents | Vision/document pipelines, real-time voice assistant |
| 8 Production Engineering | Advanced→Expert | 26–30 | 27 Evals · 28 Observability · 29 Security & guardrails · 30 Backend & deploy · 31 Cost & performance | Evaluated, traced, secured, deployed, cost-controlled systems |
| 9 Capstone | Expert | 31–34 | 32 Capstone | Your own production agent platform |

*Weeks assume about 15 h/week. Slower is fine. Depth beats speed.

## Three "tracks" you'll come out with

1. **Production AI agents**: LangGraph + MCP + evals + observability + FastAPI/Docker (modules 12–19, 27–31).
2. **Personal agents**: daily brief, inbox triage, calendar and task assistant, voice assistant (modules 16, 22–26).
3. **Automation**: n8n + Python schedulers + durable workflows + browser agents (modules 21–23).

## Why this order

- **Framework-free first (module 12).** You build the agent loop by hand, so LangChain and LangGraph become "oh, that's what this abstracts" instead of magic, and you can move to any new framework later.
- **Providers before frameworks (module 05).** Frameworks wrap provider APIs. When a framework breaks, you debug at the API level.
- **Evals and security are not afterthoughts.** Every module has tests. Phase 8 makes them systematic.
- **Templates accumulate.** Each module produces a reusable block in `12-TEMPLATES-TOOLKIT/`, and the capstone is mostly assembly.

## Weekly rhythm (bootcamp)

| Day | Activity |
|---|---|
| 1 | Concepts and mental models (lesson reading + Q&A with Claude) |
| 2 | Generic example: type it, break it, explain every line |
| 3 | Engineering example: apply it to an MDM/IT or personal-agent case |
| 4 | Lab: build it yourself, test edge cases, debug |
| 5 | Assignment + quiz + update the template + mark progress |

## Exit criteria per module

- ≥ 80% on the knowledge check.
- Lab code runs, with tests covering the happy path plus at least 2 failure cases.
- Every item in the module's quality gate is ticked.
- The module's template (if any) is moved from `planned` to `scaffolded`/`ready`.
