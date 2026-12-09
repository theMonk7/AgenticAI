# 08 — Official references

Use official documentation as the primary source for APIs and protocol behavior. Community tutorials can supplement but should not override current specs.

## OpenAI
- API docs: https://developers.openai.com/api/docs
- Responses API migration: https://developers.openai.com/api/docs/guides/migrate-to-responses
- Tools and function calling: https://developers.openai.com/api/docs/guides/tools
- Agents SDK: https://developers.openai.com/api/docs/guides/agents/sdk
- Tracing: https://developers.openai.com/api/docs/guides/agents-api/tracing

## Google Gemini
- Gemini API docs: https://ai.google.dev/gemini-api/docs
- Getting started / function calling: https://ai.google.dev/gemini-api/docs/get-started
- Streaming: https://ai.google.dev/gemini-api/docs/streaming
- Pricing and API usage: https://ai.google.dev/gemini-api/docs/pricing

## LangChain / LangGraph
- LangChain docs: https://docs.langchain.com/
- LangGraph docs: https://docs.langchain.com/oss/python/langgraph/overview
- LangGraph persistence: https://langchain-ai.github.io/langgraph/concepts/persistence/

## Protocols and security
- MCP specification: https://modelcontextprotocol.io/specification
- A2A: https://a2a-protocol.org/
- OWASP GenAI Security Project: https://genai.owasp.org/

## Local tools
- Ollama: https://ollama.com/
- n8n docs: https://docs.n8n.io/
- FastAPI: https://fastapi.tiangolo.com/
- Pydantic: https://docs.pydantic.dev/
- Docker docs: https://docs.docker.com/

## Research and versioning notes
- APIs, model names, prices, quotas and SDK syntax change frequently.
- Do not copy a model name from an old tutorial without checking current model availability.
- Record exact dependency versions in `pyproject.toml` or a lock file.
- Check provider privacy and data-use terms before sending personal, work or confidential data.
