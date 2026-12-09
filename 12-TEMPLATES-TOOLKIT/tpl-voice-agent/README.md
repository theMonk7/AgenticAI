# Voice Agent

`tpl-voice-agent` · category: **multimodal** · built in module `28-voice-agents` · status: **planned**

Real-time voice agent (speech-to-speech or STT-LLM-TTS cascade) with VAD, barge-in, tool calls and latency metrics.

## Plug-in points

- Swap realtime provider
- Add tools
- Telephony via SIP

## Stack

- `livekit-agents`
- `pipecat-ai`
- `openai`
- `google-genai`

## Usage

Code is added here when we build this template in its module. Every template follows the same contract:

- `src/` holds importable code with no hardcoded model IDs or secrets.
- `config.example.yaml` / `.env.example` lists every setting.
- `tests/` covers the happy path plus failure cases, using mocked LLM calls.
- `README.md` explains when to use it, how to plug it in, and its trade-offs.
