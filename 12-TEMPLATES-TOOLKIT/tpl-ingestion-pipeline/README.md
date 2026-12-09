# Document Ingestion Pipeline

`tpl-ingestion-pipeline` · category: **rag** · built in module `11-rag-engineering` · status: **planned**

Load, parse, chunk, embed and upsert documents incrementally, using content hashes, metadata and a pluggable vector store.

## Plug-in points

- Swap parser (Docling/Unstructured)
- Swap chunker
- Swap vector store (pgvector/Qdrant/Chroma)

## Stack

- `docling`
- `pgvector`
- `qdrant-client`
- `chromadb`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
