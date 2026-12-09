# Framework-free Agent Loop

`tpl-agent-loop` · category: **agents** · built in module `12-agent-patterns-from-scratch` · status: **planned**

A small, readable ReAct loop with budgets, stop conditions, tool errors as observations and trace events. Use it to understand frameworks or when you need zero dependencies.

## Plug-in points

- Inject LLM gateway
- Inject tool registry
- Custom stop policy

## Stack

- `pydantic`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
