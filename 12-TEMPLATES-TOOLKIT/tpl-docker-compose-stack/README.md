# Docker Compose Stack

`tpl-docker-compose-stack` · category: **deploy** · built in module `32-backend-apis-deployment` · status: **planned**

API + Postgres/pgvector + Redis + n8n + Langfuse in one compose file, with env profiles and backup scripts.

## Plug-in points

- Enable/disable services
- Prod overrides
- Backup/restore

## Stack

- `docker`
- `postgres`
- `redis`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
