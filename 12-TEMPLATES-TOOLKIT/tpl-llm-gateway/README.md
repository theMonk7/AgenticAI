# LLM Gateway (provider-neutral)

`tpl-llm-gateway` · category: **llm** · built in module `05-model-providers-apis` · status: **planned**

One interface for OpenAI (Responses API), Gemini (Interactions API) and optional Ollama. Model registry from config, streaming, fallback, usage and cost tracking.

## Plug-in points

- Add a provider by implementing ChatProvider
- Change models in models.yaml, not code
- Fallback chain per task

## Stack

- `openai`
- `google-genai>=2.3`
- `httpx`
- `pydantic`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
