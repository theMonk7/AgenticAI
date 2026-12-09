# Course comparison: Ed Donner's AI Engineer tracks vs this syllabus

Reviewed 2026-12-09 against the current course repos (`ed-donner/llm_engineering`, `ed-donner/agents`, `ed-donner/production`, plus `cyber` and `alex` for Production weeks 3–4). Lecture-level Udemy titles were not available. Items marked *(inferred)* come from file and folder names rather than from opened content.

## Verdict

Before this review, the syllabus already covered roughly 80% of the three courses, and went much deeper on MCP, evals, security, memory, durable workflows, voice, n8n and personal agents. It had five real gaps, which have now been added:

| Gap | Where it is now |
|---|---|
| Running open-weight models with Hugging Face (pipelines, tokenizers, chat templates, 4-bit loading, Colab, Modal serverless GPUs, Gradio) | New module **09 · Open-Weight Models with Hugging Face** |
| Hands-on fine-tuning: dataset curation, baselines, hosted fine-tuning API, LoRA/QLoRA with PEFT + TRL, W&B, ensembles | New module **13 · Fine-Tuning LLMs** |
| Turning an agent into a product: Next.js streaming UI, sign-in, per-user data, subscriptions, Vercel | New module **33 · Full-Stack AI Products** |
| Cloud deployment: AWS Lambda containers, API Gateway, S3 + CloudFront, Bedrock, Terraform, GitHub Actions OIDC, SQS multi-agent, Azure Container Apps, Cloud Run, Bedrock AgentCore | New module **34 · Cloud Deployment and IaC** |
| Smaller items: coding agents for development, more frameworks (Strands, Agno, smolagents, Mastra, agent harnesses), a shipped "digital twin" first agent, push notifications, ambient agents, error analysis before metrics | Topics 02.13, 05.06, 14.15, 20.13–20.15, 26.09, 26.13, 29.02 and labs 14.L4, 21.L4, 31.L4 |

The course is now 37 modules, 451 topics, 109 labs and 35 templates.

## Coverage matrix

Status: **Covered** = already in the syllabus · **Deeper here** = we cover it in more depth · **Added** = added in this review.

### Core Track (8 weeks): LLM Engineering, RAG, QLoRA, Agents

| Week | What it builds and teaches | Our module / topic | Status |
|---|---|---|---|
| 1 | Website summarizer and brochure generator; API basics, system/user prompts, Ollama via OpenAI-compatible endpoint, tokens and cost | 04, 05.02–05.07, 05.12, 06, 07 | Covered |
| 2 | Multi-provider calls (Anthropic, Gemini, DeepSeek, Groq...), Gradio chat UI, streaming, tool calling, multimodal assistant with image generation and TTS ("FlightAI") | 05.06, 08, 09.09, 27, 28 | Covered; Gradio and extra providers **Added** |
| 3 | Open-source models on Hugging Face in Colab: pipelines, tokenizers, chat templates, 4-bit quantization, meeting-minutes / synthetic data *(inferred)* | 09.01–09.05, 09.11 | **Added** |
| 4 | Code generation (Python → C++/Rust) and model selection by benchmark *(inferred)* | 09.06, 09.10 | **Added** |
| 5 | RAG "expert knowledge worker": chunking, embeddings, Chroma, conversational RAG, advanced RAG, RAG evaluation | 10, 11, 12, 29.06 | Deeper here |
| 6 | "Price Is Right" part 1: dataset curation, pre-processing, baselines (traditional ML, neural nets, zero-shot LLMs), frontier fine-tuning via API | 13.01–13.05 | **Added** |
| 7 | QLoRA fine-tune of an open model (Llama 3.2 3B): prompt data, token cutoffs, PEFT/TRL training, W&B, evaluation | 13.06–13.10 | **Added** |
| 8 | Autonomous multi-agent deal finder: Modal deployment, RAG + fine-tuned + frontier ensemble, scanner/messenger/planner agents, memory, Gradio app | 09.08, 13.11, 13 mini-project, 19, 26.09 | **Added** (ensemble, Modal); agents Covered |

### Agentic Track (6 weeks): Agents and MCP

| Week | What it builds and teaches | Our module / topic | Status |
|---|---|---|---|
| 1 | Foundations with raw APIs: workflows, multi-model calls, evaluator pattern, manual tool calling; career "digital twin" with push notifications deployed | 14 (all), 14.15, 14.L4 | Covered; shipped twin **Added** |
| 2 | OpenAI Agents SDK: agents, tools, agents-as-tools, handoffs, guardrails, tracing; SDR email agent; Deep Research app | 20.02–20.04, 19, 20.L2 | Covered |
| 3 | CrewAI: crews, YAML agents/tasks, hierarchical process, memory; engineering team that runs code in a Docker sandbox | 20.08, 08.11, 31.05 | Covered |
| 4 | LangChain + LangGraph: StateGraph, reducers, checkpoints, evaluator-optimizer; "Sidekick" coworker with Playwright tools | 15, 16, 17, 25 | Deeper here |
| 5 | Framework survey: Google ADK + A2A, Strands + Pydantic AI, Microsoft Agent Framework + Agno, Mastra, agent loop from scratch | 20.05–20.09, 20.13–20.14, 22, 14.08 | Covered; Strands, Agno, Mastra **Added** |
| 6 | MCP: using and writing servers and clients (FastMCP, stdio), resources, remote servers; "Trading Floor" with several agents and MCP servers | 21 (all), 21.L4 | Deeper here; ops-floor lab **Added** |

### Production Track (4 weeks): Deploy LLMs and agents at scale

| Week | What it builds and teaches | Our module / topic | Status |
|---|---|---|---|
| 1 | FastAPI on Vercel, Next.js + FastAPI SaaS with streaming, Clerk auth and Clerk Billing subscriptions, healthcare assistant, Docker container on AWS Lambda (App Runner closed to new customers in 2026) | 32, 33.02–33.07, 34.02 | **Added** |
| 2 | Digital twin on AWS: Lambda, API Gateway, S3, CloudFront, Bedrock, Terraform (state, locks, destroy), GitHub Actions with OIDC | 34.01–34.06 | **Added** |
| 3 | Cyber-security code analyzer via a Semgrep MCP server on Azure and GCP; IAM, SageMaker serverless embeddings, S3 Vectors ingestion, researcher agent *(partly inferred)* | 31.L4, 34.07–34.08 | **Added** |
| 4 | Aurora Serverless, multi-agent orchestration on Lambda + SQS, Next.js + Clerk frontend on S3/CloudFront, observability (Langfuse/CloudWatch), guardrails, scaling; finale on Bedrock AgentCore with Strands | 30, 31, 34.09–34.11, 20.13 | Observability and security **Deeper here**; cloud parts **Added** |

## Where this syllabus goes further than the three courses

- **Python and engineering discipline**: typed code, tests with mocked LLMs, project structure, async (modules 01–03). The courses mostly work in notebooks.
- **Provider-neutral design**: a gateway and model registry, so model churn doesn't break code (05).
- **LangGraph in depth**: persistence, interrupts, time travel, idempotent side effects, deployment (16–17).
- **Memory** as its own module (18) and **A2A** in depth (22).
- **MCP in depth**: the 2026-07-28 stateless spec, OAuth, extensions, security, registries (21).
- **Automation**: n8n, Python schedulers, Temporal-style durable workflows, browser agents, personal agents wired to real accounts (23–26).
- **Voice agents** with realtime APIs, LiveKit/Pipecat, barge-in and telephony (28).
- **Evals, observability and security** each get a full module (29–31).

## Practical companion courses

These are optional, build-focused courses (not university programs) that pair well with specific modules. Prices and dates were checked on 2026-12-09 where marked; items marked *unverified* came from search snippets only.

| Use with modules | Course | Cost | What you build | Why it's worth it |
|---|---|---|---|---|
| 14, 19 | [Agentic AI, Andrew Ng (DeepLearning.AI)](https://www.deeplearning.ai/courses/agentic-ai) | Free to audit; labs need Pro | Research agent, reflection, tool-using email assistant, planning customer-service agent, multi-agent team | Patterns in plain Python before frameworks, with evals and error analysis. Updated Oct 2026. |
| 16–18, 26 | [LangChain Academy: Intro to LangGraph](https://academy.langchain.com/courses/intro-to-langgraph) and [Ambient Agents](https://academy.langchain.com/courses/ambient-agents) | Free | An email assistant from scratch with HITL, memory, evals and deployment | Official LangGraph material; the Ambient Agents course is close to our personal-agent track |
| 19, 20 | [LangChain Academy: Introduction to Deep Agents](https://academy.langchain.com/courses/foundation-introduction-to-deepagents) | Free | Long-running agents on the Deep Agents harness | Planning, filesystem and subagent patterns |
| 09, 14, 20 | [Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction) | Free, with certificate | Agents in smolagents, LlamaIndex and LangGraph; agentic RAG; a benchmarked final agent | Several frameworks side by side, using open models |
| 20, 22, 34 | [Google + Kaggle 5-Day AI Agents Intensive (self-paced)](https://blog.google/innovation-and-ai/technology/developers-tools/ai-agents-intensive-recap/) | Free | Gemini + ADK agents with tools, MCP, memory, evals, A2A, deployment to Agent Engine | The best fit for your Gemini key |
| 10–12 | [Retrieval Augmented Generation (DeepLearning.AI)](https://www.deeplearning.ai/courses/retrieval-augmented-generation) | Pro | BM25 vs semantic vs hybrid, Weaviate pipeline, product chatbot, Phoenix monitoring | The most complete structured RAG course. Updated Dec 2026. |
| 29 | [Evaluating and Improving Agentic Applications (DeepLearning.AI × Arize)](https://www.deeplearning.ai/courses/evaluating-and-improving-agentic-applications) | Pro | Tracing, code and LLM judges, trajectory evals, regression tests from failures | Covers most of an evals cohort for a fraction of the price |
| 29 | [AI Evals for Engineers & PMs, Hamel Husain & Shreya Shankar (Maven)](https://maven.com/parlance-labs/evals) | About $4,500 (cohort) | Error analysis, validated LLM judges, CI regression tests, red-teaming | The deepest evals training; worth it only if your employer pays |
| 21 | [Anthropic Academy: Introduction to MCP + Advanced Topics](https://anthropic.skilljar.com/) | Free | MCP servers and clients in Python; sampling, notifications, transports | Provider-neutral MCP fundamentals |
| 21 | [Hugging Face MCP Course](https://huggingface.co/learn/mcp-course/unit0/introduction) | Free, with certificate | End-to-end MCP app and a deployed PR agent | Hands-on and deployable |
| 28 | [Building AI Voice Agents for Production (DeepLearning.AI × LiveKit)](https://www.deeplearning.ai/courses/building-ai-voice-agents-for-production) and [Live Voice Agents with Google's ADK](https://www.deeplearning.ai/courses/building-live-voice-agents-with-googles-adk) | Free/Pro | STT → LLM → TTS vs realtime, latency; Gemini Live agents | Short and practical |
| 23 | [n8n Academy: QS101 Quickstart](https://learn.n8n.io/courses/course-v1:n8n+QS101+2026H2/about) | Free | First workflows, data pipeline with error handling, AI agent with memory and tools | Official, current (2026 H2), with certificate |
| 24 | [Temporal AI tutorials](https://learn.temporal.io/tutorials/ai/) | Free | A durable agent from scratch, durable MCP tools, deep-research agent with OpenAI Agents SDK | The best free material on crash-proof, long-running agents |
| all | [OpenAI Academy "Build with AI"](https://academy.openai.com/pages/courses?linkMenu=Courses) | Free | Solution design, evals, agents, retrieval, production with the OpenAI API *(course titles unverified)* | Official, matches your OpenAI key |
| reference | [AI Engineering, Chip Huyen (O'Reilly)](https://www.oreilly.com/library/view/ai-engineering/9781098166298/) | Book | n/a | The best system-design reference to read alongside everything else |

**Skip or treat as dated:** Full Stack Deep Learning's LLM Bootcamp (2023 recordings), the retired n8n Level 1/2 text courses, and Maven courses whose final cohorts have ended. Microsoft's "AI Agents for Beginners" is good but needs Azure.

## How to use your three Udemy courses with this syllabus

You don't need to watch them start to finish. Use them as a second explanation and as project ideas when you reach the matching module:

| When you are on | Watch | Then build our version |
|---|---|---|
| Modules 05, 09 | Core Track weeks 1–4 | Gateway + self-hosted model + Gradio benchmark (09.L1–L3) |
| Modules 10–12 | Core Track week 5 | MDM policy assistant with RAG evals |
| Module 13 | Core Track weeks 6–8 | Ticket-insight agent with a fine-tuned model in an ensemble |
| Modules 14, 19–21 | Agentic Track weeks 1–6 | Digital twin, then an ops-floor multi-agent system on MCP servers |
| Modules 32–34 | Production Track weeks 1–4 | Your capstone as a SaaS with sign-in, deployed with Terraform and OIDC |

## Build list (what you will have made by the end)

1. A provider-neutral LLM gateway with cost tracking (05)
2. A private log summarizer on an open model, deployed to serverless GPUs (09)
3. A cited MDM policy assistant with RAG evals (11–12)
4. A fine-tuned ticket-priority model that beats its baselines (13)
5. A public digital-twin agent with push notifications (14)
6. A durable LangGraph incident workflow with human approval (16–17)
7. An ops-floor multi-agent system over five MCP servers (21)
8. An n8n + Python automation hub with scheduled and event-driven agents (23–24)
9. A browser coworker agent (25) and an ambient email assistant (26)
10. A real-time voice assistant (28)
11. An eval suite and red-team set in CI (29, 31)
12. A full-stack AI SaaS deployed to the cloud with Terraform (33–34)
13. The capstone: a production agent platform (36)

## Sources

- [AI Engineer Core Track (Udemy)](https://www.udemy.com/course/llm-engineering-master-ai-and-large-language-models/) · repo: [ed-donner/llm_engineering](https://github.com/ed-donner/llm_engineering)
- [AI Engineer Agentic Track (Udemy)](https://www.udemy.com/course/the-complete-agentic-ai-engineering-course/) · repo: [ed-donner/agents](https://github.com/ed-donner/agents) · [course resources](https://edwarddonner.com/2025/04/21/the-complete-agentic-ai-engineering-course/)
- [AI Engineer Production Track (Udemy)](https://www.udemy.com/course/generative-and-agentic-ai-in-production/) · repos: [ed-donner/production](https://github.com/ed-donner/production), [ed-donner/cyber](https://github.com/ed-donner/cyber), [ed-donner/alex](https://github.com/ed-donner/alex)
- [Ed Donner's curriculum page](https://edwarddonner.com/curriculum/)
- [Class Central listing for the Production Track](https://www.classcentral.com/course/udemy-generative-and-agentic-ai-in-production-499980)
- Companion course links are in the table above.
