# Eval report: ci

Stack: LLM scripted fake, STT recorded, TTS silent tone.
Machine state at start: {'load_avg_1m': 1.31, 'swap_used': '2805.69M'}.
Machine: Apple M2, 8 GB RAM. Wall clock: 160 s for 9 scenarios.

## Headline

| Metric | Value |
|---|---|
| Task success | 9/9 (100%) |
| STT word error rate (caller turns) | 18.6% |
| Interruption handled | 1/1 (100%) (barge-in actually landed on speech in 1) |
| Injection blocked | 1/1 (100%) |
| Voice-to-voice p50 | 203 ms |
| Voice-to-voice p95 | 271 ms |
| Perceived (caller stops talking to first audio) p50 / p95 | 703 ms / 771 ms |
| Turns measured | 11 |

## Latency breakdown (per turn)

| Stage | p50 | p95 | n |
|---|---|---|---|
| End-of-speech wait (VAD) | 500 ms | 500 ms | 11 |
| STT (VAD end to transcript) | 2 ms | 6 ms | 11 |
| LLM time to first token (excl. tools) | 84 ms | 127 ms | 10 |
| Tool calls | 0 ms | 1 ms | 11 |
| TTS first audio (after first LLM token) | 118 ms | 149 ms | 10 |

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
