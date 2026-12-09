# 05 — Dedicated voice-agent engineering track

Voice is a first-class product track, not a final cosmetic feature.

## Architecture options

### Pipeline voice agent
Microphone → VAD/endpointing → speech-to-text → agent runtime → text-to-speech → speaker.

Advantages: modular, replaceable components, easier transcript inspection and testing.
Trade-offs: additional latency and possible loss of paralinguistic information.

### Realtime speech-to-speech agent
Audio stream → realtime multimodal model → audio response and tool events.

Advantages: more natural turn-taking and potentially lower perceived latency.
Trade-offs: provider/runtime coupling, harder debugging, model-specific session semantics and cost.

We will implement the modular pipeline first, then compare a realtime provider path.

## Required topics

1. Audio formats, sample rates, channels and buffering.
2. Microphone permissions and capture.
3. VAD, endpointing and silence handling.
4. STT, partial transcripts and confidence.
5. Dialogue state and clarification.
6. Tool call planning and schema validation.
7. TTS and streaming playback.
8. Barge-in: stop playback and cancel in-flight work.
9. Realtime WebSocket sessions.
10. Tool handoff and structured events.
11. Latency measurement and user-perceived responsiveness.
12. Noisy environments, echo, language switching and recovery.
13. Privacy, recording consent and retention.
14. Approval and confirmation for high-impact actions.

## Voice commands for the capstone

- "Summarize my open learning tasks."
- "Search my course notes for LangGraph checkpointing."
- "Analyze this log file and explain the top errors."
- "Draft a weekly learning report."
- "Run the local n8n workflow."
- "Create a reminder for tomorrow." (approval/confirmation required)

## Voice acceptance criteria

- User can interrupt the assistant.
- Assistant stops speech and cancels obsolete work.
- Ambiguous commands trigger a clarification question.
- Tool calls are validated and authorized by application code.
- Side effects require policy-based approval.
- Every turn has a trace ID.
- Transcript and audio retention are configurable.
- Text-only fallback exists if microphone or audio provider fails.
