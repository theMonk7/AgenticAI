# MCP Client Adapter

`tpl-mcp-client` · category: **protocols** · built in module `21-mcp` · status: **planned**

Connect any agent (LangGraph, OpenAI, Gemini) to one or many MCP servers, with tool filtering and approval.

## Plug-in points

- Allow-list tools
- Multi-server config
- Convert to framework tools

## Stack

- `mcp`
- `langchain-mcp-adapters`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
