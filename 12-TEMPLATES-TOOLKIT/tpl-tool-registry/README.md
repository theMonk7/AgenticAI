# Tool Registry & Safe Executor

`tpl-tool-registry` · category: **agents** · built in module `08-tool-calling` · status: **planned**

Decorator-based typed tools exported as JSON schema for any provider, with permission classes (read/write/destructive), timeouts, idempotency keys and an audit log.

## Plug-in points

- Register a function as a tool
- Require approval for write tools
- Export to OpenAI/Gemini/MCP formats

## Stack

- `pydantic`
- `jsonschema`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
