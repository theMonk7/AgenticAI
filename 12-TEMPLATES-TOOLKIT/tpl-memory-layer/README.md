# Memory Layer

`tpl-memory-layer` · category: **agents** · built in module `18-memory-state` · status: **planned**

Short-term trimming/summarization plus long-term semantic/episodic memory with write policies, namespaces per user and deletion support.

## Plug-in points

- Swap store backend
- Custom write policy
- Per-user namespaces

## Stack

- `langgraph`
- `pgvector`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
