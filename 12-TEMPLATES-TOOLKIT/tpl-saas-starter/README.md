# AI SaaS Starter

`tpl-saas-starter` · category: **deploy** · built in module `33-full-stack-ai-products` · status: **planned**

Next.js frontend + FastAPI agent backend with streaming chat, tool-call cards, approval UI, sign-in, per-user isolation, plans and usage limits.

## Plug-in points

- Mount any agent behind /chat
- Swap auth provider
- Define plans and limits in config

## Stack

- `Next.js`
- `FastAPI`
- `Clerk/Auth0`
- `Stripe`

## Usage

Code is added here when we build this template in its module. Same contract as every template: `src/`, `.env.example`/`config.example.yaml`, `tests/` with mocked LLM calls, and a README on when and how to plug it in.
