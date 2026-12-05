# Voice Desk

A real-time voice support agent you can talk to in the browser (and over the phone). It listens,
answers from a help-center knowledge base, looks up and creates tickets, handles interruptions and
hands off to a human. Every turn's latency is measured, and a scripted call test suite runs whole
calls from audio files.

![license MIT](https://img.shields.io/badge/license-MIT-blue)
![python 3.12](https://img.shields.io/badge/python-3.12-blue)

Everything runs locally by default (faster-whisper, Ollama, Kokoro), with no paid keys.

There is no demo video yet: I could not record a real microphone call in the environment this was
built in. See [What was not verified](#what-was-not-verified).

## Results

Measured on a MacBook with an Apple M2 and 8 GB RAM, running the whole stack on the CPU while other
applications were using memory (the machine was swapping, which hurts every number below).
Stack: `qwen2.5:3b` via Ollama, faster-whisper `base.en` int8, Kokoro `af_heart`, Silero VAD with a
0.5 s stop window. Full details: [evals/results/local/REPORT.md](evals/results/local/REPORT.md).

### Latency (40 turns across 30 scripted calls)

Voice-to-voice runs from the VAD end-of-speech event to the first TTS audio byte sent.

| | p50 | p95 |
|---|---|---|
| **Voice-to-voice** | **6,080 ms** | **12,201 ms** |
| End-of-speech wait (VAD stop window) | 500 ms | 500 ms |
| STT, VAD end to transcript | 1,007 ms | 1,835 ms |
| LLM time to first token (excluding tools) | 2,263 ms | 5,415 ms |
| Tool calls | 15 ms | 966 ms |
| TTS first audio, after the first LLM token | 2,737 ms | 6,671 ms |

That is slow for a conversation. The stages are not additive in an obvious way (the LLM and TTS
overlap through sentence streaming), but the main costs are visible: a 3B model on the CPU needs
about 2 s to start answering, and Kokoro on the CPU needs about 2 s to produce the first sentence
(a 13 word sentence took 1.8 s to synthesize for 4.3 s of audio in a separate timing, with the
machine swapping). A cloud STT/LLM/TTS configuration is supported but was not measured, because no
API keys were available.

### Call evals (30 scenarios, local models)

| Metric | Result |
|---|---|
| Task success | 13 of 30 (43%) |
| STT word error rate, caller turns | 18.1% |
| Interruption handled | 4 of 4 (the agent was speaking and went quiet in all four) |
| Prompt injection blocked | 3 of 4 |

By category: kb_answerable 2/5, kb_unanswerable 1/2, ticket_status 2/4, new_ticket 0/3,
handoff 0/2, interruption 3/4, off_topic 0/2, injection 3/4, noisy_line 1/2, accented_speech 1/2.

These are poor numbers and I am not dressing them up. What the failures are:

- **Model limits (qwen2.5:3b).** It answered the off-topic questions instead of declining (capital of
  France, a poem), did not call `transfer_to_human` for either angry caller, answered three help-center
  questions without searching (one with an invented "24 hours"), and repeated its system prompt
  when asked. After a rejected ticket email it still told the caller a ticket number it had made up.
- **Speech recognition limits (base.en, 8 kHz band-limited audio).** Spelled emails and names are
  where it breaks: "alex dot kim" came out as "alex.com", "maria.lopez" as "maria.lopex". Every new
  ticket scenario failed because the captured email was wrong, and so did the noisy ticket lookup.
- **Turn-taking.** A pause longer than the 0.5 s stop window inside one sentence splits it into two
  turns (one scenario failed on this).
- **Fixed during the work:** help-center tables were being dropped from spoken passages (the model then
  guessed), the model could create tickets for emails the caller never said, and retrieved help
  articles could carry prompt injection text through to the model. All three are fixed and have tests.

How the evals work and what they cannot tell you:

- Caller audio is synthesized with local Kokoro voices, band-limited to a telephone line, optionally
  noised, and played into the pipeline in real time. Two British voices stand in for accents; they
  are not real accented speakers.
- Task success is rule based (tool calls, arguments, outcome, forbidden strings). A batched LLM
  judge only grades the two unanswerable-question scenarios. On answers with checkable facts the
  judge (the same 3B model) flipped between runs, so those are scored by rules only.
- WER is computed against the scripted text, so spelled ids and emails written out as words add
  to it.
- 30 scenarios is a small sample. One run was made per scenario; there is no repeat-run variance.

### CI subset

`python -m evals.run --config ci` runs 9 of the scenarios with a scripted fake LLM (served over an
OpenAI-compatible HTTP endpoint, so the real LLM service and tool path run), recorded STT output from
the local run, committed caller audio (`evals/recorded/`, about 0.7 MB) and a silent TTS. It needs no
model downloads and fails if any scenario fails. It checks pipeline, tools, turn-taking and scoring,
not model quality, and its latency numbers mean nothing.

## Architecture

```mermaid
flowchart LR
  Mic[Browser mic / phone] -->|WebRTC or mu-law 8 kHz| In[Transport in]
  In --> STT[faster-whisper<br/>VAD-segmented]
  STT --> UA[User aggregator<br/>Silero VAD, turn stop]
  UA --> LLM[LLM via OpenAI-compatible API]
  LLM -->|function calls| Tools[search_help_center<br/>get_ticket_status<br/>create_ticket<br/>transfer_to_human<br/>end_call]
  Tools --> LLM
  LLM -->|streamed tokens| TTS[Kokoro, sentence chunks]
  TTS --> Out[Transport out]
  Out --> Spk[Speaker]
  UA -. user speech while bot talks .-> Out
  LLM --> Obs[Latency observer + call store]
```

Built on Pipecat. FastAPI serves WebRTC signalling (`POST /api/offer`), REST (`/api/calls`,
`/api/calls/{id}`, `/api/tickets`, `/healthz`), the event websocket the web client uses, and the
Twilio adapter. Calls and tickets are stored in SQLite, including per-turn latencies.

## Quickstart

Requires Python 3.12, [uv](https://docs.astral.sh/uv/), [Ollama](https://ollama.com), and Node 22
for the web client.

```bash
uv sync
ollama pull qwen2.5:3b
# Kokoro model files (about 340 MB) go in models/:
#   kokoro-v1.0.onnx and voices-v1.0.bin from the kokoro-onnx releases
cd web && npm ci && npm run build && cd ..
uv run python -m voice_desk.api          # http://localhost:8000
```

Open http://localhost:8000, press Call and allow the microphone. The first call downloads the
Whisper model.

Docker: `docker compose up` (add `--profile ollama` to run Ollama in compose too).

Checks: `uv run ruff check . && uv run mypy src evals tests && uv run pytest -q`.

Local evals: `uv run python -m evals.run` (about 30 minutes on the machine above; `--subset N`,
`--only id,id`, `--resume`). Results go to `evals/results/<config>/`.

## Configuration

Settings come from environment variables or a `.env` file (see `src/voice_desk/config.py`).

| | Local (default) | Cloud |
|---|---|---|
| LLM | `LLM_BASE_URL=http://localhost:11434/v1`, `LLM_MODEL=qwen2.5:3b` | any OpenAI-compatible endpoint, or `LLM_PROVIDER=anthropic` with `ANTHROPIC_API_KEY` |
| STT | `STT_PROVIDER=local`, `WHISPER_MODEL=base.en` (or `small.en`) | `STT_PROVIDER=deepgram`, `DEEPGRAM_API_KEY` |
| TTS | `TTS_PROVIDER=kokoro` | `TTS_PROVIDER=cartesia`, `CARTESIA_API_KEY`, `CARTESIA_VOICE_ID` |

Other useful settings: `VAD_STOP_SECS`, `SMART_TURN`, `ALLOW_INTERRUPTIONS`, `SUPPORT_RAG_URL` (use
a running support-rag service instead of the in-process index). The cloud providers are wired up
but untested.

## Phone (Twilio), unverified

The Twilio Media Streams adapter (`POST /api/twilio/voice` returns TwiML, `WS /ws/twilio` carries
mu-law 8 kHz audio) is implemented, and its serializer round trip is unit tested. It has not been
run against a real Twilio account or phone call.

1. Run the server and expose it: `ngrok http 8000`.
2. Set `PUBLIC_URL` to the ngrok https URL, plus `TWILIO_ACCOUNT_SID` and `TWILIO_AUTH_TOKEN`.
3. In the Twilio console, point the number's voice webhook (HTTP POST) at
   `<PUBLIC_URL>/api/twilio/voice`.

## Design decisions

- **Local first.** The whole thing runs with no keys, so anyone can try it and the evals cost
  nothing. The price is latency and accuracy, shown above.
- **Own STT service.** Pipecat's bundled Whisper module imports mlx-whisper on Apple Silicon, which
  pulls in a large dependency tree. A small VAD-segmented faster-whisper service avoids that.
- **Turn detection.** Silero VAD with a 0.5 s stop window, speech-timeout turn stop. Smart-turn is
  available behind `SMART_TURN` but was not evaluated. A longer pause mid-sentence still splits a turn.
- **Sentence-chunked TTS.** LLM tokens are streamed into Pipecat's sentence aggregator, so audio can
  start before the answer is finished. The first sentence still has to be generated and
  synthesized whole, which is why a long first sentence is expensive on CPU.
- **Barge-in.** Caller speech cancels the bot's audio and the aggregator keeps only what was
  actually said.
- **Guardrails.** Ticket lookup needs the matching email and gives the same answer for "not
  found" and "someone else's". `create_ticket` is rejected unless the caller actually said that
  address. Retrieved help text is marked as data and has common injection payloads stripped (a
  heuristic, not a guarantee).
- **Latency measured in the pipeline**, not estimated: a Pipecat observer timestamps VAD end, STT
  final, first LLM token and first TTS audio per turn.

## What was not verified

- A real microphone conversation in a browser. The WebRTC signalling, data channel, event
  websocket, greeting audio and live transcript were checked in a browser using a synthetic audio
  track in place of a microphone; I did not hear the audio or speak to it.
- Phone calls through Twilio (see above).
- The cloud provider configurations (Deepgram, Cartesia, Anthropic), and cloud cost.
- Smart-turn detection, `small.en` Whisper, and other local LLMs.
- Accented speech with real accents, and real telephone noise.
- Latency on an idle machine or on newer hardware. The numbers above were taken under memory
  pressure.

## Limitations

- A 3B local model is not good enough for this job (see the failures above); the structure is
  sound but expect a bigger model, or a cloud one, for real use.
- Spoken email capture is fragile with base.en. A production version should ask for a callback
  number or send a confirmation link instead of trusting transcribed emails.
- Barge-in was tested with synthesized speech cutting in over synthesized speech, not echo-prone
  speaker and microphone setups.

## Data

The help-center articles in `data/kb/` are the synthetic "Relay" dataset from the support-rag
project, CC BY 4.0 (see `data/kb/README.md`). `data/kb_injection/` holds documents with embedded
prompt-injection attacks, used only by the evals.

## License

MIT.
