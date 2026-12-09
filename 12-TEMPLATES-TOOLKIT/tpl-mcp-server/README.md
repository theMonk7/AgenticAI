# MCP Server

`tpl-mcp-server` · category: **protocols** · built in module `19-mcp` · status: **planned**

Python MCP server exposing tools, resources and prompts over stdio and streamable HTTP, with auth hooks and tests via MCP Inspector.

## Plug-in points

- Wrap any internal API as MCP tools
- Add OAuth
- Publish to a registry

## Stack

- `mcp`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
