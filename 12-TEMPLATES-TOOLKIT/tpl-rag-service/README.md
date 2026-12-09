# RAG Service

`tpl-rag-service` · category: **rag** · built in module `11-advanced-agentic-rag` · status: **planned**

Retrieval (hybrid + rerank) plus a grounded, cited answer generator with an eval hook. Exposed as a function, a tool and an API.

## Plug-in points

- Plug any retriever
- Add query rewriting
- Expose as tool to agents

## Stack

- `langchain`
- `rank-bm25`
- `ragas`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
