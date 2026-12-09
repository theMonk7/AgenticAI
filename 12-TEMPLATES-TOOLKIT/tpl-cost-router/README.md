# Cost & Latency Router

`tpl-cost-router` · category: **ops** · built in module `31-performance-cost-optimization` · status: **planned**

Route requests across models by difficulty and budget, with prompt/semantic caching, batch/flex modes and budget alerts.

## Plug-in points

- Routing policy
- Cache backend
- Budget thresholds

## Stack

- `redis`
- `numpy`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
