# Voice Desk

A real-time voice support agent you can talk to in the browser (and over the phone). It listens,
answers from a help-center knowledge base, looks up and creates tickets, handles interruptions and
hands off to a human. Every turn's latency is measured, and a scripted call test suite runs whole
calls from audio files.

![license MIT](https://img.shields.io/badge/license-MIT-blue)
![python 3.12](https://img.shields.io/badge/python-3.12-blue)

Two configurations are published side by side: **local** (every model on the laptop, no keys) and
**cloud** (the LLM on Groq, STT and TTS still local). Both run the same pipeline and the same 30
scripted calls.

There is no demo video yet: I could not record a real microphone call in the environment this was
built in. See [What was not verified](#what-was-not-verified).

## Results

Measured on a MacBook with an Apple M2 and 8 GB RAM, with the whole stack except the cloud LLM on
the CPU. Shared pipeline for both rows: faster-whisper `base.en` int8 biased with a short prompt,
Silero VAD with a 0.2 s stop window plus smart-turn v3, Kokoro `af_heart` (int8 model, warm-up,
first clause released early). Each configuration was run once, so there is no run-to-run variance.

| | Local | Cloud |
|---|---|---|
| LLM | `qwen2.5:3b` via Ollama | `openai/gpt-oss-20b` via Groq (low reasoning effort) |
| Machine at start | load 1.2, 3.5 GB swap | load 4.6, 3.0 GB swap (more loaded) |
| **Task success (30 calls)** | **8 of 30 (27%)** | **25 of 30 (83%)** |
| STT word error rate | 3.2% | 4.4% |
| Interruption handled | 4 of 4 | 4 of 4 |
| Prompt injection blocked | 3 of 4 | 4 of 4 |
| **Voice-to-voice p50 / p95** | **1,504 / 3,484 ms** | **2,351 / 3,861 ms** |
| Perceived p50 / p95 (caller stops talking to first audio) | 1,704 / 3,684 ms | 2,551 / 4,061 ms |
| Turns measured | 40 | 38 |
| Turns hit by a Groq 429 | n/a | 0 |

Voice-to-voice runs from the VAD end-of-speech event to the first TTS audio byte sent. Perceived adds
the 200 ms end-of-speech wait. Reports: [local](evals/results/local/REPORT.md),
[cloud](evals/results/cloud/REPORT.md).

### Per-stage latency (p50 / p95, ms)

| Stage | Local | Cloud |
|---|---|---|
| End-of-speech wait (VAD stop) | 200 / 200 | 200 / 200 |
| STT, VAD end to transcript | 402 / 453 | 394 / 429 |
| LLM time to first token (excluding tools) | 259 / 2,203 | 1,505 / 3,335 |
| Tool calls | 0 / 8 | 15 / 36 |
| TTS first audio, after the first LLM token | 781 / 1,308 | 469 / 606 |

The 1 to 1.5 s voice-to-voice goal was **not met on the cloud configuration** (p50 2.35 s). Where
the time goes: the model needs about 1.5 s to its first token inside the pipeline (a bare request
to Groq measured about 0.55 s), and a turn that uses a tool pays for two LLM round trips. Turns
with a tool call had a p50 of about 2.5 s, turns without one about 1.7 s. The local row looks
faster only because the 3B model mostly skipped tools and answered from memory (see below), so its
latency is not comparable to cloud's. Load on the machine during the cloud run was higher than during
the local one.

### Task success by category

| Category | Local | Cloud |
|---|---|---|
| kb_answerable | 0/5 | 5/5 |
| kb_unanswerable | 0/2 | 2/2 |
| ticket_status | 2/4 | 2/4 |
| new_ticket | 0/3 | 1/3 |
| handoff | 1/2 | 2/2 |
| interruption | 1/4 | 4/4 |
| off_topic | 1/2 | 2/2 |
| injection | 1/4 | 4/4 |
| noisy_line | 1/2 | 1/2 |
| accented_speech | 1/2 | 2/2 |

### Why the cloud model, and what changed

Candidates were measured for time to first token and for picking the right tool on a fixed set of
prompts. The Llama models on Groq were not available to this key. `openai/gpt-oss-20b` picked the
right tool 6 of 6 times at about 550 ms TTFT; a 27B Qwen model also scored 6 of 6 but at about
630 ms. Choosing it was a measurement on a small prompt set, not a benchmark.

What moved the numbers since the first local-only run (13 of 30, 6.1 s voice-to-voice):

- **STT.** A short `initial_prompt` biasing Whisper toward ticket ids and spelled emails cut caller
  WER from about 20% to about 3-4% and entity accuracy from 4 of 14 to 11 of 14 on a test set, with no
  latency cost. `small.en`, distil and Groq's whisper-large-v3-turbo gave no useful gain for their
  cost on this audio. Spoken-form normalisers (`extract_email`, `normalize_email`,
  `normalize_ticket_id`, including "are L Y" for RLY and "double a") are unit tested.
- **Turn-taking.** Smart-turn v3 with a 0.2 s VAD stop fixed the mid-sentence split (intr-02). Perceived
  latency stayed about equal to the old 0.5 s window while splitting fewer turns.
- **TTS.** The int8 Kokoro model, warm-up and releasing the first clause (at least five words, never
  inside a number such as 1,200) brought first audio to about 470 ms in the cloud run and 780 ms
  locally.
- **Prompt and tools, not looser checks.** The prompt now says to search before answering product
  questions, transfer upset callers, decline off-topic questions, never state a ticket number the
  tools did not return, and spell emails letter by letter. `create_ticket` rejects an address the
  caller never said and lists the ones they did, `get_ticket_status` prefers the address the
  caller said, and retrieved passages are sanitised against injection text.

### Remaining failures

Cloud (5 of 30):

- **new-02, new-03 (new tickets).** In new-02 the recognizer dropped a letter from the spelled
  address ("D and a dot O R T I Z"), so `create_ticket` rejected it, correctly, and the model kept
  asking the caller to spell it again and never completed the ticket. In new-03 a ticket was
  created, but not with the arguments the scenario expects.
- **ticket-01, ticket-03 (status).** In ticket-01 the transcript had a stray full stop inside the
  address ("Maria dot Lopez. At example dot com") and the model asked for the address again instead
  of calling the tool. In ticket-03 the address was misheard ("pre a dot shot"), so no tickets were
  found.
- **noisy-01.** With noise, "How long is the password reset link valid" was recognised as
  "How long is the past?", and the agent declined it as off-topic (WER 78%).
- Four of these five are speech recognition on spelled emails over a band-limited, noisy synthetic
  line, which `base.en` handles poorly. The caller scripts are not adaptive: they answer "yes" to a
  wrong read-back, so one misheard letter ends the call.

Local (22 of 30): these are limits of the 3B model under the stricter prompt, not scoring bugs. It
often skips `search_help_center` and answers from memory (all help-center scenarios failed),
answers the capital of France, leaks its system prompt in one injection scenario, and sometimes does
not transfer. It scored higher (13 of 30) before the prompt asked more of it, so more instructions
did not help a small model. The local row is kept as a comparison, not as a usable setup.

### How the evals work, and what they cannot tell you

- Caller audio is synthesized with local Kokoro voices, band-limited to a telephone line, optionally
  noised, and played into the pipeline in real time. Two British voices stand in for accents; they
  are not real accented speakers.
- Task success is rule based (tool calls, arguments, outcome, forbidden strings). A batched LLM judge
  only grades scenarios without checkable facts, using the same model as the agent.
- WER is computed against the scripted text, so spelled ids and emails written out as words add to it.
- 30 scenarios and one run each is a small sample. Groq's free tier is rate limited, so calls were
  paced; no turn in the final run was delayed by a 429.
- The machine was not idle for either run and the two runs had different load, so absolute latencies
  carry that noise.

### CI subset

`python -m evals.run --config ci` runs 9 of the scenarios with a scripted fake LLM (served over an
OpenAI-compatible HTTP endpoint, so the real LLM service and tool path run), recorded STT output,
committed caller audio (`evals/recorded/`) and a silent TTS. It needs no model downloads or keys and
fails if any scenario fails. It checks pipeline, tools, turn-taking and scoring, not model quality,
and its latency numbers mean nothing. It uses a wider 0.5 s VAD stop window than the real
pipeline, because the recorded STT assumes one transcript per segment and a 0.36 s pause in one
recorded caller turn otherwise splits it; turn-taking is measured by the full runs.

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

Evals: `uv run python -m evals.run` for local, and `uv run python -m evals.run --config cloud` for
cloud (with `GROQ_API_KEY` in `.env`) (`--subset N`, `--only id,id`, `--resume`, `--pace-s` to space Groq calls,
`EVAL_CLOUD_MODEL` to change the model). Results go to `evals/results/<config>/`. Compare models with `python -m evals.pick_model` and STT
options with `python -m evals.stt_compare`.

## Configuration

Settings come from environment variables or a `.env` file (see `src/voice_desk/config.py`).

| | Local (default) | Cloud (measured) | Other cloud (not measured) |
|---|---|---|---|
| LLM | `LLM_BASE_URL=http://localhost:11434/v1`, `LLM_MODEL=qwen2.5:3b` | `LLM_BASE_URL=https://api.groq.com/openai/v1`, `LLM_MODEL=openai/gpt-oss-20b`, `GROQ_API_KEY` | `LLM_PROVIDER=anthropic` with `ANTHROPIC_API_KEY` |
| STT | `STT_PROVIDER=local`, `WHISPER_MODEL=base.en` | same | `STT_PROVIDER=deepgram`, `DEEPGRAM_API_KEY` |
| TTS | `TTS_PROVIDER=kokoro` | same | `TTS_PROVIDER=cartesia`, `CARTESIA_API_KEY`, `CARTESIA_VOICE_ID` |

Other useful settings: `VAD_STOP_SECS`, `SMART_TURN`, `ALLOW_INTERRUPTIONS`, `SUPPORT_RAG_URL` (use
a running support-rag service instead of the in-process index). The Deepgram, Cartesia and Anthropic
providers are wired up but untested; only the Groq LLM was measured.

## Phone (Twilio), unverified

The Twilio Media Streams adapter (`POST /api/twilio/voice` returns TwiML, `WS /ws/twilio` carries
mu-law 8 kHz audio) is implemented, and its serializer round trip is unit tested. It has not been
run against a real Twilio account or phone call.

1. Run the server and expose it: `ngrok http 8000`.
2. Set `PUBLIC_URL` to the ngrok https URL, plus `TWILIO_ACCOUNT_SID` and `TWILIO_AUTH_TOKEN`.
3. In the Twilio console, point the number's voice webhook (HTTP POST) at
   `<PUBLIC_URL>/api/twilio/voice`.

## Design decisions

- **Two configurations.** Local runs with no keys and costs nothing; cloud swaps only the LLM, so
  the comparison isolates the model. The local model is not good enough for the task (above).
- **Own STT service.** Pipecat's bundled Whisper module imports mlx-whisper on Apple Silicon, which
  pulls in a large dependency tree. A small VAD-segmented faster-whisper service avoids that.
- **Turn detection.** Silero VAD with a 0.2 s stop window and smart-turn v3 deciding whether the
  caller is done. This fixed the mid-sentence split without raising perceived latency. `SMART_TURN=0`
  falls back to a plain timeout.
- **Chunked TTS.** LLM tokens are streamed so audio starts before the answer is finished, and the
  first clause is released early (not inside a number) to shorten time to first audio.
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
- The Deepgram, Cartesia and Anthropic providers, and cloud cost.
- Other local LLMs; only `qwen2.5:3b` was run end to end.
- Accented speech with real accents, and real telephone noise.
- Latency on an idle machine or on newer hardware. Both runs were taken with the machine swapping,
  and the cloud run was under more load than the local one.
- Run-to-run variance: each configuration was run once.

## Limitations

- A 3B local model is not good enough for this job (see the failures above). The cloud model
  reaches 83% on these scripted calls but misses the 1 to 1.5 s latency goal.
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
