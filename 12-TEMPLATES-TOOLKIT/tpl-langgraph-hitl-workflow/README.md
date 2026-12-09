# Durable HITL Workflow

`tpl-langgraph-hitl-workflow` · category: **agents** · built in module `15-langgraph-advanced` · status: **planned**

Checkpointed workflow with interrupt-for-approval, resume, idempotent side effects and Postgres/SQLite persistence.

## Plug-in points

- Mark a node as needing approval
- Swap checkpointer
- Resume from any thread id

## Stack

- `langgraph>=1.2`
- `langgraph-checkpoint-postgres`
- `langgraph-checkpoint-sqlite`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
