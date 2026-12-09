# Prompt Library

`tpl-prompt-library` · category: **llm** · built in module `06-prompt-context-engineering` · status: **planned**

Versioned prompt templates on disk with variables, metadata, A/B variants and a test harness.

## Plug-in points

- Add prompt files
- Pin a version per environment
- Attach eval cases to a prompt

## Stack

- `jinja2`
- `pyyaml`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
