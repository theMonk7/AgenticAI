# Open Model Serving

`tpl-open-model-serving` · category: **llm** · built in module `09-open-models-huggingface` · status: **planned**

Serve an open-weight model (or a LoRA adapter) behind an OpenAI-compatible endpoint on vLLM, Ollama or Modal serverless GPUs, so the LLM gateway can route to it by config.

## Plug-in points

- Swap model or adapter by name
- Local (Ollama) or GPU (vLLM/Modal) backend
- Warm-start and scale-down settings

## Stack

- `transformers`
- `vllm`
- `modal`
- `ollama`

## Usage

Code is added here when we build this template in its module. Same contract as every template: `src/`, `.env.example`/`config.example.yaml`, `tests/` with mocked LLM calls, and a README on when and how to plug it in.
