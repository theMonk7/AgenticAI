# Terraform AWS Agent Stack

`tpl-terraform-aws-agent` · category: **deploy** · built in module `34-cloud-deployment-iac` · status: **planned**

Terraform modules for an agent API on Lambda (container image), API Gateway, S3 + CloudFront frontend, Bedrock access, SQS workers, budgets, plus a GitHub Actions OIDC deploy workflow.

## Plug-in points

- Enable/disable components
- dev/prod workspaces
- Swap Bedrock for direct APIs

## Stack

- `terraform`
- `aws`
- `github-actions`

## Usage

Code is added here when we build this template in its module. Same contract as every template: `src/`, `.env.example`/`config.example.yaml`, `tests/` with mocked LLM calls, and a README on when and how to plug it in.
