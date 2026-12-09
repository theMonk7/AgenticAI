# Agentic AI Engineer Masterclass (v2)

A Python course that takes you from beginner to building production-grade AI agents, personal agents and automations. It is taught concept-first: every topic explains **what**, **why**, **how it works inside**, **when to use it and when not to**, then a generic example, then a real engineering example, then a lab you build yourself.

**37 modules · 451 topics · 109 labs · 35 reusable templates · ~607 hours** (about 40 weeks at 15 h/week; go at whatever pace you can sustain)

| | |
|---|---|
| Learner | Utkarsh Raj (Python: intermediate refresh) |
| Models | OpenAI API + Google Gemini API by default; Ollama optional |
| Stack | Python 3.12+, uv, Pydantic v2, LangChain 1.x, LangGraph 1.2.x, MCP (spec 2026-07-28), A2A, n8n 2.x, FastAPI, Docker |
| Dashboard | `dashboard/` deployed by GitHub Pages and reading this repo live through the GitHub API |
| Current checkpoint | see `progress.json` (or the dashboard) |

## Start here

1. Read [`01-ROADMAP/README.md`](01-ROADMAP/README.md) for the phases, levels and the order to learn things in.
2. Skim [`01-ROADMAP/SYLLABUS.md`](01-ROADMAP/SYLLABUS.md), which lists every topic of every module on one page.
3. Read [`02-LEARNING-CONTRACT/README.md`](02-LEARNING-CONTRACT/README.md) for how each lesson is taught and assessed.
4. Set up the dashboard: [`dashboard/README.md`](dashboard/README.md).
5. Start Module 00. To continue later, tell Claude: **"Checkpoint 00.01: continue."** (see [`09-PROGRESS/CHECKPOINT-PROTOCOL.md`](09-PROGRESS/CHECKPOINT-PROTOCOL.md)).

## Repository map

| Folder | What lives there |
|---|---|
| `00-COURSE-FOUNDATIONS/` | Learning philosophy, mental models, how to study |
| `01-ROADMAP/` | Roadmap (phases/levels) + generated full syllabus |
| `02-LEARNING-CONTRACT/` | Teaching contract, lesson template, data format (the "DB schema") |
| `03-MODULES/<NN-slug>/` | `module.json` (source of truth), generated `README.md`, then `lessons/`, `labs/`, `code/` as we go |
| `04-PROJECTS/` | Cumulative portfolio projects |
| `05-VOICE-AGENT-TRACK/` | Deep-dive notes for the voice track |
| `06-TOOLS-AND-STACK/` | Current (Dec 2026) tools, APIs and versions, with verification dates |
| `07-EMERGING-TOPICS/` | Fast-moving areas to keep watching |
| `08-REFERENCES/` | Official docs and reading list |
| `09-PROGRESS/` | Checkpoint protocol and progress notes |
| `10-ARCHITECTURE-DECISIONS/` | ADRs you write as you build |
| `11-SETUP/` | Machine + API key + dashboard setup |
| `12-TEMPLATES-TOOLKIT/` | Reusable, plug-anywhere modules (built during the course) |
| `dashboard/` | Static progress dashboard (index.html = UI, core.js = GitHub data engine) |
| `scripts/` | `build_docs.py` (regenerate READMEs) and `validate.py` (check data) |
| `progress.json` | Your checkpoint + per-topic status (the dashboard writes this) |
| `course-manifest.json` | Course meta, phases, levels, scan paths |
| `_archive/` | Copilot's original v1 module drafts (kept for reference, ignored by the dashboard) |

## How content is added (generic by design)

Everything is a file that follows a naming convention. Nothing is registered by hand:

- New lesson: `03-MODULES/16-langgraph-core/lessons/16.03-conditional-routing.md` appears under topic 16.03 automatically.
- New module: a new folder with a `module.json` appears in the roadmap automatically.
- New template: `12-TEMPLATES-TOOLKIT/<tpl-id>/template.json` appears in the Toolkit tab automatically.

After any change: `python3 scripts/validate.py && python3 scripts/build_docs.py`, then commit and push. The dashboard picks up the new commit within about a minute.

## API keys vs subscriptions

ChatGPT Plus/Pro and Gemini Advanced/Google AI plans are **consumer** subscriptions and do **not** include API usage. Create API keys and enable billing separately at platform.openai.com and aistudio.google.com, and set spend limits. Keys live in `.env` (gitignored) and are never committed.
