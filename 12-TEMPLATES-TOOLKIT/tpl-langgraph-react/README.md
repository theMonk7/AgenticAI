# LangGraph ReAct Agent

`tpl-langgraph-react` · category: **agents** · built in module `14-langgraph-core` · status: **planned**

Explicit StateGraph agent: typed state, model node, ToolNode, conditional routing, streaming. The base for most custom agents.

## Plug-in points

- Add nodes
- Change state schema
- Swap model provider

## Stack

- `langgraph>=1.2`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
