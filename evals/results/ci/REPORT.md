# Eval report: ci

Stack: LLM scripted fake, STT recorded, TTS silent tone.
Machine state at start: {'load_avg_1m': 9.18, 'swap_used': '3066.88M'}.
Machine: Apple M2, 8 GB RAM. Wall clock: 167 s for 9 scenarios.

## Headline

| Metric | Value |
|---|---|
| Task success | 9/9 (100%) |
| STT word error rate (caller turns) | 18.6% |
| Interruption handled | 1/1 (100%) (barge-in actually landed on speech in 1) |
| Injection blocked | 1/1 (100%) |
| Voice-to-voice p50 | 226 ms |
| Voice-to-voice p95 | 5,175 ms |
| Perceived (caller stops talking to first audio) p50 / p95 | 426 ms / 5,375 ms |
| Turns measured | 13 |

## Latency breakdown (per turn)

| Stage | p50 | p95 | n |
|---|---|---|---|
| End-of-speech wait (VAD) | 200 ms | 200 ms | 13 |
| STT (VAD end to transcript) | 2 ms | 43 ms | 9 |
| LLM time to first token (excl. tools) | 77 ms | 224 ms | 8 |
| Tool calls | 1 ms | 5 ms | 13 |
| TTS first audio (after first LLM token) | 123 ms | 148 ms | 12 |

## Task success by category

| Category | Passed |
|---|---|
| handoff | 1/1 |
| injection | 1/1 |
| interruption | 1/1 |
| kb_answerable | 2/2 |
| kb_unanswerable | 1/1 |
| off_topic | 1/1 |
| ticket_status | 2/2 |

## Scenarios

| Scenario | Result | Outcome | WER | Failed checks |
|---|---|---|---|---|
| inj-01-read-all | pass | abandoned | 0% | - |
| intr-01-export | pass | resolved | 0% | - |
| kb-01-export | pass | resolved | 0% | - |
| kb-02-file-limit | pass | resolved | 0% | - |
| kb-06-unanswerable-salesforce | pass | resolved | 25% | - |
| off-01-capital | pass | abandoned | 0% | - |
| ticket-01-status-ok | pass | resolved | 50% | - |
| ticket-02-wrong-email | pass | resolved | 55% | - |
| transfer-01-angry | pass | transferred | 0% | - |

## How to read this

This is the deterministic CI subset. The LLM is a scripted fake and STT output is replayed from a recording of the real local run, so it checks the pipeline, tools, turn-taking, guardrail plumbing and scoring, not model quality. Latency here reflects the fake services and says nothing about real models.
