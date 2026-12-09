# 07 — Emerging and advanced topics to keep in scope

## Watch list: what changed recently (as of 2026-12-09)

- **Gemini Interactions API** went GA in June 2026 and is the recommended surface. `generateContent` is legacy. Managed agents (Deep Research, Antigravity) are called through the same API → modules 05, 20.
- **MCP spec 2026-07-28** made the core stateless (no initialize handshake). Extensions: Tasks, MCP Apps, Skills over MCP → module 21.
- **Hosted agent runtimes**: OpenAI's hosted Agents API (beta) and Gemini managed agents shift the loop server-side. Compare them with self-hosted LangGraph → modules 20, 32, 34.
- **A2A v1.0** and Linux Foundation governance for agent standards → module 22.
- **Deep-agent harnesses** (planning + filesystem + subagents) → module 19.
- Model churn: OpenAI GPT-6.x family and Gemini 4 family, with deprecations every few months. This is why the course uses a config-driven model registry → module 05.

These topics are included as dedicated lessons or advanced electives. Their maturity varies; distinguish stable engineering practices from preview APIs and fast-moving research.

## Included in the core course

1. **Context engineering:** context selection, compaction, memory, retrieval and tool-result shaping.
2. **Agent evaluation:** trajectory evaluation, tool correctness, task completion, regression sets and human review.
3. **Agent observability:** traces, spans, token/cost tracking, latency and failure analytics.
4. **MCP:** tool/context interoperability, transports, authorization and security.
5. **A2A:** task-oriented communication between independent agents; compare with MCP and ordinary APIs.
6. **Realtime voice:** speech-to-speech, streaming, turn-taking, barge-in and tool execution.
7. **Multimodal RAG:** shared or aligned retrieval over text, image, audio, video and documents.
8. **Computer-use agents:** browser/UI automation, visual grounding, sandboxing and explicit approval.
9. **Durable execution:** checkpoints, resumability, retries and idempotent side effects.
10. **Small/local models:** quantization, routing, local inference and privacy/performance trade-offs.
11. **Guardrails and policy engines:** application-enforced tool permissions, approval and data controls.
12. **Agent identity and authorization:** scoped credentials and delegated authority.
13. **Agent security:** prompt injection, goal hijack, tool misuse, memory poisoning, supply-chain risks and unexpected code execution.
14. **Workflow/agent boundary:** deciding when deterministic automation is preferable to an autonomous agent.
15. **Long-running background agents:** queues, schedules, resumability, progress events and cancellation.

## Advanced electives

- Graph RAG and knowledge graphs.
- Fine-tuning, LoRA/QLoRA and distillation.
- Model serving and inference optimization (vLLM and other serving runtimes).
- Browser agents and computer-use safety.
- Agent simulation and synthetic data generation.
- Multi-agent communication protocols and interoperability.
- On-device/edge inference.
- Speech diarization and multilingual voice experiences.
- Policy-as-code and formal verification ideas for tool permissions.
- Cost-aware model routing and cascade systems.

## Industry update discipline

Before teaching an emerging topic:
1. Check the official specification or vendor documentation.
2. Record access date and version.
3. Label stable, beta, preview or experimental features.
4. Explain vendor lock-in and alternatives.
5. Add a minimal reproducible lab.
6. Do not make a preview feature a critical dependency of the capstone unless there is a stable fallback.
