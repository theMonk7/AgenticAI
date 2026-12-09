# A2A Agent

`tpl-a2a-agent` · category: **protocols** · built in module `20-a2a-interoperability` · status: **planned**

Expose an agent as an A2A server (agent card, tasks, streaming) and call remote A2A agents as tools.

## Plug-in points

- Wrap any agent
- Publish agent card
- Remote agent as tool

## Stack

- `a2a-sdk`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
