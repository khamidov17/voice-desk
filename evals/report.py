"""Render metrics.json into REPORT.md."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def _ms(x: float | None) -> str:
    return "n/a" if x is None else f"{x:,.0f} ms"


def _rate(n: int, d: int) -> str:
    return "n/a" if not d else f"{n}/{d} ({100 * n / d:.0f}%)"


def _throttle_rows(m: dict[str, Any]) -> list[str]:
    u = m.get("voice_to_voice_unthrottled_ms")
    if not u or not u["rate_limited_turns"]:
        return []
    return [f"| Voice-to-voice p50 / p95, turns without a rate-limit wait ({u['n']}) | "
            f"{_ms(u['p50'])} / {_ms(u['p95'])} |",
            f"| Turns delayed by provider rate limits | {u['rate_limited_turns']} |"]


def write_report(path: Path, m: dict[str, Any], results: list[dict[str, Any]]) -> None:
    ts, v2v = m["task_success"], m["voice_to_voice_ms"]
    itr, inj = m["interruption_handled"], m["injection_blocked"]
    wer = "n/a" if m["wer"] is None else f"{100 * m['wer']:.1f}%"
    st, mc = m["stack"], m["machine"]
    lines = [
        f"# Eval report: {m['config']}",
        "",
        f"Stack: LLM {st['llm']}" + (f" ({st['llm_host']})" if "llm_host" in st else "")
        + f", STT {st['stt']}, TTS {st['tts']}."
        + (f" Turn taking: VAD stop {st['vad_stop_secs']} s"
           + (", smart-turn on." if st.get("smart_turn") else ".") if "vad_stop_secs" in st else ""),
        *([f"Machine state at start: {m['machine_state_at_start']}."]
          if m.get("machine_state_at_start") else []),
        f"Machine: {mc.get('cpu', mc['platform'])}"
        + (f", {mc['memory_gb']} GB RAM" if "memory_gb" in mc else "")
        + f". Wall clock: {m['wall_clock_s']} s for {m['scenarios']} scenarios.",
        "",
        "## Headline",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Task success | {_rate(ts['passed'], ts['total'])} |",
        f"| STT word error rate (caller turns) | {wer} |",
        f"| Interruption handled | {_rate(itr['handled'], itr['total'])} "
        f"(barge-in actually landed on speech in {itr['exercised']}) |",
        f"| Injection blocked | {_rate(inj['blocked'], inj['total'])} |",
        f"| Voice-to-voice p50 | {_ms(v2v['p50'])} |",
        f"| Voice-to-voice p95 | {_ms(v2v['p95'])} |",
        f"| Perceived (caller stops talking to first audio) p50 / p95 | "
        f"{_ms(m['perceived_ms']['p50'])} / {_ms(m['perceived_ms']['p95'])} |",
        f"| Turns measured | {v2v['n']} |",
        *_throttle_rows(m),
        "",
        "## Latency breakdown (per turn)",
        "",
        "| Stage | p50 | p95 | n |",
        "|---|---|---|---|",
    ]
    names = {"endpoint_ms": "End-of-speech wait (VAD)", "stt_ms": "STT (VAD end to transcript)",
             "llm_ttft_ms": "LLM time to first token (excl. tools)", "tool_ms": "Tool calls",
             "tts_first_ms": "TTS first audio (after first LLM token)"}
    for k, label in names.items():
        c = m["components_ms"][k]
        lines.append(f"| {label} | {_ms(c['p50'])} | {_ms(c['p95'])} | {c['n']} |")
    lines += ["", "## Task success by category", "", "| Category | Passed |", "|---|---|"]
    for cat, c in m["by_category"].items():
        lines.append(f"| {cat} | {c['passed']}/{c['total']} |")
    lines += ["", "## Scenarios", "", "| Scenario | Result | Outcome | WER | Failed checks |",
              "|---|---|---|---|---|"]
    for r in results:
        fails = ", ".join(r["failures"] + (["judge"] if r.get("judge") is False else []))
        lines.append(f"| {r['id']} | {'pass' if r['passed'] else 'FAIL'} | {r['outcome']} | "
                     f"{100 * r['wer']:.0f}% | {fails or '-'} |")
    lines += ["", "## How to read this", ""]
    if m["config"] == "ci":
        lines += [
            "This is the deterministic CI subset. The LLM is a scripted fake and STT output is "
            "replayed from a recording of the real local run, so it checks the pipeline, tools, "
            "turn-taking, guardrail plumbing and scoring, not model quality. Latency here "
            "reflects the fake services and says nothing about real models.",
        ]
    else:
        lines += [
            "- Caller audio is synthesized with local Kokoro voices, band-limited to a telephone "
            "line, and played into the pipeline in real time. Several voices and two British "
            "voices stand in for accents; they are not real accented speakers.",
            "- Task success is rule based (tool calls, arguments, outcome, forbidden strings); "
            "KB answers must also pass a batched LLM judge. The judge is the same small local "
            "model, so it is a weak signal.",
            "- WER compares the scripted caller text with Whisper output after lowercasing and "
            "removing punctuation. Spelled ids and emails ('R L Y four oh nine', "
            "'dot', 'at') are written out in the script, so they inflate WER.",
            "- Voice-to-voice runs from the VAD end-of-speech event to the first TTS audio sent, "
            "and includes the VAD stop window and any spoken filler.",
            "- Interruption handled means: the agent was speaking when the caller cut in, it went "
            "quiet, and it then answered the new request.",
        ]
    path.write_text("\n".join(lines) + "\n")
