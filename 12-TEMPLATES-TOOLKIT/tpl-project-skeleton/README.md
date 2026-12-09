# Project Skeleton

`tpl-project-skeleton` · category: **foundation** · built in module `00-setup-and-orientation` · status: **planned**

uv-managed Python project layout with src/, tests/, settings, logging, ruff, pytest and a Makefile/justfile. Start every new agent project from this.

## Plug-in points

- Rename package
- Add dependencies via uv add
- Drop in any other template under src/

## Stack

- `uv`
- `ruff`
- `pytest`
- `pydantic-settings`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
