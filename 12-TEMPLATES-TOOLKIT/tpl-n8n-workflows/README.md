# n8n Workflow Pack

`tpl-n8n-workflows` · category: **automation** · built in module `21-n8n-workflow-automation` · status: **planned**

Importable n8n JSON workflows: webhook to agent API, scheduled digest, error workflow, approval via chat, and an MCP-enabled AI Agent.

## Plug-in points

- Import JSON
- Point HTTP node at your API
- Swap credentials

## Stack

- `n8n 2.x`
- `docker`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
