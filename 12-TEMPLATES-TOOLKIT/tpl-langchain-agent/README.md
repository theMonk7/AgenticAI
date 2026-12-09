# LangChain Agent

`tpl-langchain-agent` · category: **agents** · built in module `15-langchain` · status: **planned**

create_agent with tools, structured output and middleware (summarization, PII redaction, HITL, model fallback).

## Plug-in points

- Add middleware
- Change model via init_chat_model
- Attach tools from registry

## Stack

- `langchain>=1`
- `langgraph`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
