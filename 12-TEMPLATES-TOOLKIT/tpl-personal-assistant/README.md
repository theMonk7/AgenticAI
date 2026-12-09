# Personal Assistant Kit

`tpl-personal-assistant` · category: **integration** · built in module `26-personal-agents-integrations` · status: **planned**

OAuth connectors (Gmail, Calendar, Slack/Telegram, Notion, GitHub), a daily brief, inbox triage and notification routing with least-privilege scopes.

## Plug-in points

- Add a connector
- Add a scheduled routine
- Change notification channel

## Stack

- `google-api-python-client`
- `python-telegram-bot`
- `slack-sdk`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
