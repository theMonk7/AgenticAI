# Agent API Service

`tpl-agent-api-service` · category: **deploy** · built in module `32-backend-apis-deployment` · status: **planned**

FastAPI service wrapping any agent, with SSE streaming, auth, thread/session ids, background jobs, health checks and OpenAPI.

## Plug-in points

- Mount any graph/agent
- Change auth
- Add endpoints

## Stack

- `fastapi`
- `uvicorn`
- `sse-starlette`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
