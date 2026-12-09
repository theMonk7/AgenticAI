# Module 00 labs

| Lab | Where the steps are | Done when |
|---|---|---|
| **00.L1 Reproducible workspace** | Lesson 00.03 → **Guided lab** section | `rm -rf .venv && uv sync` rebuilds the env and `uv run python -c "import openai, google.genai"` works |
| **00.L2 Two-provider hello world** | Lesson 00.08 → **Guided lab** section | `hello_llm.py` exits 0 for both providers, and each deliberate break gives a clear fix-it message |
| **00.L3 Secret leak drill** | Lesson 00.07 → **Engineering example** (steps 1–4) and **Guided lab** sections | gitleaks blocks a fake token commit; your rotation runbook is in the lab journal |

Mark each lab in the dashboard when you finish it: module page → **Practice** section, below the topics.

## Mini-project: Workbench doctor

Build `doctor.py`: one command that tells you whether this machine is ready for the course.

**Requirements**

1. Checks `python`, `uv` and `git` versions; optionally `docker` and `ollama`.
2. Checks `.env` exists and that `OPENAI_API_KEY` and `GEMINI_API_KEY` are set, **without printing them**.
3. Checks `.env` is gitignored (run `git check-ignore .env` and read the exit code).
4. Pings each provider with the cheapest model from `config/models.toml`, a tiny prompt and a short output limit, and reports latency.
5. Optionally pings Ollama at `http://localhost:11434` and Docker (`docker info`).
6. Prints a green/red table and exits 1 if anything **required** failed.

**Rules:** standard library plus the packages already in the workspace. Reuse ideas from `check_env.sh` and `hello_llm.py`, but write it yourself. Start from `doctor_starter.py`, which has the structure and TODOs.

**Stretch:** add `--json` output so CI or the dashboard could consume it later.

When you're done, ask Claude for a code review: "Review my 00 mini-project doctor.py like a production PR."
