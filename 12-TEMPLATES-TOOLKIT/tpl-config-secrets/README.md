# Config & Secrets

`tpl-config-secrets` · category: **foundation** · built in module `02-software-engineering-for-ai` · status: **planned**

Typed settings loaded from env/.env with validation, per-environment profiles and secret redaction in logs.

## Plug-in points

- Add a field to Settings
- Swap .env for a secrets manager
- Inject settings via dependency

## Stack

- `pydantic-settings`
- `python-dotenv`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
