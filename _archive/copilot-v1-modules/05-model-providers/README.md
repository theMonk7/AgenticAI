# Model Providers: OpenAI, Gemini and Ollama

## Learning objective
Use multiple model providers behind clean adapters and understand provider-specific capabilities.

## Topic inventory
1. Provider-neutral model interface
2. OpenAI API authentication, Responses API and supported tools
3. OpenAI function calling and structured outputs
4. Gemini API authentication and Interactions API
5. Gemini function calling, streaming and multimodal capabilities
6. Ollama local model lifecycle and HTTP/API integration
7. Provider capability matrix and feature detection
8. Timeouts, rate limits, retries and quota handling
9. Model routing and fallback policies
10. Data handling, retention, privacy and cost controls

## Required explanation for every topic
For each numbered topic, the lesson author must deliver:
1. Definition and intuitive mental model.
2. Why it exists and the engineering problem it solves.
3. Internal mechanics and execution/data flow.
4. When to use it, when not to use it, and alternatives.
5. **Generic example:** small, self-contained, with concrete input and expected output.
6. **Engineering example:** applied to an AI assistant, RAG pipeline, agent, voice system or automation.
7. Edge cases, failure modes, debugging and performance considerations.
8. Security/privacy implications.
9. Guided lab, independent assignment and assessment questions.

## Generic example
Implement a common generate_text interface with three fake providers and verify that application code is independent of provider.

## Engineering use case
Route private/offline tasks to Ollama, general reasoning to a selected hosted provider, and realtime voice to a provider with suitable streaming audio support.

## Guided lab
Create OpenAI, Gemini and Ollama adapters with the same application contract and a provider capability registry.

## Independent assignment
Implement a provider router with per-provider timeouts, safe fallback, structured error mapping, usage capture and tests using mocks.

## Mini-project
Local-first model gateway with provider selection and usage dashboard.

## Completion and code-review checklist
- [ ] Can explain the concept without relying on framework jargon.
- [ ] Can implement the generic example from a blank file.
- [ ] Can explain each important line and data transformation.
- [ ] Can implement the engineering example with typed contracts.
- [ ] Has tests for happy path, invalid input, boundary conditions and failure.
- [ ] Has measured or reasoned about complexity, latency or resource use where applicable.
- [ ] Has considered security and privacy.
- [ ] Has documented setup, run instructions and trade-offs.

## Quality gate
API subscriptions and API billing are separate; never assume consumer subscription includes API credits. Do not log secrets or sensitive prompts.

## Progress
- Status: Not started
- Lessons completed: 0
- Assignment: Not submitted
- Review score: Pending
- Notes/blockers: None
