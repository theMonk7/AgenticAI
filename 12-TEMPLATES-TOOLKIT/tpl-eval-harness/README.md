# Eval Harness

`tpl-eval-harness` · category: **ops** · built in module `29-evaluation-testing` · status: **planned**

Dataset-driven evals: deterministic checks, LLM-as-judge rubrics, RAG metrics and agent trajectory checks, with a CI regression gate.

## Plug-in points

- Add dataset
- Add metric
- Fail CI below threshold

## Stack

- `pytest`
- `deepeval`
- `ragas`
- `promptfoo`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
