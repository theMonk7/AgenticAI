# Scheduled & Durable Agent Jobs

`tpl-scheduled-agent` · category: **automation** · built in module `22-python-automation-durable-workflows` · status: **planned**

Run agents on cron or events, with queues, idempotency keys, retries, a dead-letter queue and an optional Temporal workflow.

## Plug-in points

- Add a job
- Change schedule
- Move to Temporal for durability

## Stack

- `apscheduler`
- `arq`
- `temporalio`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
