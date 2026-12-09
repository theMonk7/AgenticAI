# Resilient Async HTTP Client

`tpl-async-http-client` · category: **foundation** · built in module `03-async-concurrency` · status: **planned**

httpx AsyncClient wrapper with timeouts, retries with jittered backoff, rate limiting and structured error types.

## Plug-in points

- Per-host rate limits
- Custom retry predicate
- Hooks for tracing

## Stack

- `httpx`
- `tenacity`
- `anyio`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
