# Multi-agent Supervisor

`tpl-multi-agent-supervisor` · category: **agents** · built in module `17-multi-agent-systems` · status: **planned**

Supervisor plus specialist agents, with handoffs, shared and isolated context, and per-agent budgets.

## Plug-in points

- Add a specialist
- Switch to swarm/handoff topology
- Subagents as tools

## Stack

- `langgraph>=1.2`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
