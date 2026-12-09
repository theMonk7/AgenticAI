# 01 · Master roadmap (v2)

Beginner to Expert in 10 phases, 37 modules. Each module ends with a **quality gate**. Don't move on until you pass it; the dashboard shows where you are.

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
| 1 Python & Engineering | Beginner | 1–3 | 01 Python for AI · 02 Software engineering (incl. coding agents) · 03 Async | Typed, tested, async Python services |
| 2 LLM Foundations | Beginner→Intermediate | 4–8 | 04 LLM fundamentals · 05 Providers & APIs · 06 Prompt/context engineering · 07 Structured outputs · 08 Tool calling · 09 Open models with Hugging Face | A provider-neutral gateway, extractors, tool-using assistants, a self-hosted open model with a Gradio demo |
| 3 Knowledge & Retrieval | Intermediate→Advanced | 9–13 | 10 Embeddings & vector search · 11 RAG · 12 Advanced/agentic RAG · 13 Fine-tuning (LoRA/QLoRA) | A cited knowledge assistant and a fine-tuned model that beats its baselines |
| 4 Agents & Frameworks | Intermediate→Advanced | 14–20 | 14 Agent patterns from scratch · 15 LangChain · 16 LangGraph core · 17 LangGraph advanced · 18 Memory · 19 Multi-agent · 20 SDK landscape | A deployed digital twin, then durable, stateful, human-in-the-loop agents in any framework |
| 5 Protocols | Advanced | 21–22 | 21 MCP · 22 A2A & interop | MCP servers/clients, an ops-floor multi-agent simulation, A2A agents |
| 6 Automation & Personal Agents | Advanced | 23–26 | 23 n8n · 24 Python automation & durable workflows · 25 Browser/computer-use · 26 Personal agents | Scheduled, event-driven and ambient agents wired to Gmail, Calendar, Slack/Telegram and the web |
| 7 Multimodal & Voice | Advanced | 27–28 | 27 Multimodal · 28 Voice agents | Vision/document pipelines, real-time voice assistant |
| 8 Production Engineering | Advanced→Expert | 29–36 | 29 Evals · 30 Observability · 31 Security & guardrails · 32 Backend APIs · 33 Full-stack AI products · 34 Cloud deployment & IaC · 35 Cost & performance | Evaluated, secured products with sign-in and billing, deployed to AWS/Azure/GCP with Terraform |
| 9 Capstone | Expert | 37–40 | 36 Capstone | Your own production agent platform |

*Weeks assume about 15 h/week. Slower is fine. Depth beats speed.

## Three "tracks" you'll come out with

1. **Production AI agents**: LangGraph + MCP + evals + observability + FastAPI/Docker (modules 14–21, 29–35).
2. **Personal agents**: daily brief, inbox triage, calendar and task assistant, voice assistant (modules 18, 24–28, 33).
3. **Automation**: n8n + Python schedulers + durable workflows + browser agents (modules 23–25).

## Why this order

- **Framework-free first (module 14).** You build the agent loop by hand, so LangChain and LangGraph become "oh, that's what this abstracts" instead of magic, and you can move to any new framework later.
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
