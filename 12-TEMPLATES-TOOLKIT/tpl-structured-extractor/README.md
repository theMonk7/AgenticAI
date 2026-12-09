# Structured Extractor

`tpl-structured-extractor` · category: **llm** · built in module `07-structured-outputs` · status: **planned**

Turn messy text, documents or logs into validated Pydantic objects, with provider-native schemas and a validation-repair loop.

## Plug-in points

- Swap the output model
- Add field validators
- Batch mode for many records

## Stack

- `pydantic`
- `openai`
- `google-genai`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
