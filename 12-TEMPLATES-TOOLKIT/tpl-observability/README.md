# Observability Kit

`tpl-observability` · category: **ops** · built in module `30-observability-llmops` · status: **planned**

OpenTelemetry GenAI tracing plus Langfuse/LangSmith exporters, PII-safe logging, and cost and latency dashboards.

## Plug-in points

- Switch backend
- Add custom spans
- Redaction rules

## Stack

- `opentelemetry-sdk`
- `langfuse`
- `langsmith`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
