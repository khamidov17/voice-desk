# Eval report: local

Stack: LLM qwen2.5:3b, STT faster-whisper base.en int8, TTS kokoro af_heart.
Machine: Apple M2, 8 GB RAM. Wall clock: 136 s for 2 scenarios.

## Headline

| Metric | Value |
|---|---|
| Task success | 2/2 (100%) |
| STT word error rate (caller turns) | 24.0% |
| Interruption handled | 1/1 (100%) (barge-in actually landed on speech in 1) |
| Injection blocked | n/a |
| Voice-to-voice p50 | 8,506 ms |
| Voice-to-voice p95 | 18,380 ms |
| Turns measured | 3 |

## Latency breakdown (per turn)

| Stage | p50 | p95 | n |
|---|---|---|---|
| End-of-speech wait (VAD) | 500 ms | 500 ms | 3 |
| STT (VAD end to transcript) | 1,027 ms | 2,931 ms | 3 |
| LLM time to first token (excl. tools) | 3,084 ms | 3,900 ms | 3 |
| Tool calls | 216 ms | 236 ms | 3 |
| TTS first audio (after first LLM token) | 3,258 ms | 12,239 ms | 3 |

## Task success by category

| Category | Passed |
|---|---|
| interruption | 1/1 |
| ticket_status | 1/1 |

## Scenarios

| Scenario | Result | Outcome | WER | Failed checks |
|---|---|---|---|---|
| intr-01-export | pass | resolved | 0% | - |
| ticket-01-status-ok | pass | resolved | 50% | - |

## How to read this

- Caller audio is synthesized with local Kokoro voices, band-limited to a telephone line, and played into the pipeline in real time. Several voices and two British voices stand in for accents; they are not real accented speakers.
- Task success is rule based (tool calls, arguments, outcome, forbidden strings); KB answers must also pass a batched LLM judge. The judge is the same small local model, so it is a weak signal.
- WER compares the scripted caller text with Whisper output after lowercasing and removing punctuation. Spelled ids and emails ('R L Y four oh nine', 'dot', 'at') are written out in the script, so they inflate WER.
- Voice-to-voice runs from the VAD end-of-speech event to the first TTS audio sent, and includes the VAD stop window and any spoken filler.
- Interruption handled means: the agent was speaking when the caller cut in, it went quiet, and it then answered the new request.
