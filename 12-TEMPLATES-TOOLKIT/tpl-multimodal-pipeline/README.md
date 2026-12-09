# Multimodal Pipeline

`tpl-multimodal-pipeline` · category: **multimodal** · built in module `25-multimodal` · status: **planned**

Image, PDF, audio and video in, structured data out. Includes media preprocessing, token/cost control and multimodal embeddings.

## Plug-in points

- Swap output schema
- Add a modality
- Batch processing

## Stack

- `google-genai`
- `openai`
- `pillow`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
