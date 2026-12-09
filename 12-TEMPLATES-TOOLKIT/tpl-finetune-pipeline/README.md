# Fine-Tuning Pipeline

`tpl-finetune-pipeline` · category: **llm** · built in module `13-fine-tuning-llms` · status: **planned**

Dataset curation and splits, baselines, hosted-API fine-tuning and QLoRA training with PEFT/TRL, W&B tracking and a standard evaluation report.

## Plug-in points

- Swap dataset and target field
- Switch base model
- Hosted API or open QLoRA path

## Stack

- `datasets`
- `peft`
- `trl`
- `bitsandbytes`
- `wandb`
- `scikit-learn`

## Usage

Code is added here when we build this template in its module. Same contract as every template: `src/`, `.env.example`/`config.example.yaml`, `tests/` with mocked LLM calls, and a README on when and how to plug it in.
