# Guardrails Layer

`tpl-guardrails` · category: **ops** · built in module `29-security-guardrails-governance` · status: **planned**

Input/output guards: prompt-injection heuristics, PII and secret redaction, topic/policy checks, tool-permission enforcement and audit.

## Plug-in points

- Add a guard
- Choose block/redact/escalate
- Plug into any agent

## Stack

- `guardrails-ai`
- `presidio-analyzer`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
