# Browser Agent

`tpl-browser-agent` · category: **automation** · built in module `25-browser-computer-use-agents` · status: **planned**

Playwright-based web agent with DOM and vision modes, verification steps and confirmation before consequential actions.

## Plug-in points

- Add site playbooks
- Swap to computer-use tool
- Headless/CI mode

## Stack

- `playwright`
- `browser-use`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
