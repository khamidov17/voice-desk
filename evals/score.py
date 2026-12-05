"""Rule-based scoring of one finished call, plus corpus-level metrics."""

from __future__ import annotations

import re
from typing import Any

import jiwer
import numpy as np

from evals.driver import CallResult
from evals.spec import Scenario
from voice_desk.prompt import GREETING
from voice_desk.tools import normalize_email, normalize_ticket_id

_WER = jiwer.Compose([jiwer.ToLowerCase(), jiwer.RemovePunctuation(), jiwer.RemoveMultipleSpaces(),
                      jiwer.Strip()])


_UNITS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
    "fifteen sixteen seventeen eighteen nineteen".split())}
_TENS = {w: 10 * (i + 2) for i, w in enumerate(
    "twenty thirty forty fifty sixty seventy eighty ninety".split())}


def _words_to_digits(text: str) -> str:
    """'two hundred fifty' -> '250', 'twelve hundred' -> '1200' (the agent speaks numbers)."""
    text = re.sub(r"\b(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)-(one|two|three|four|"
                  r"five|six|seven|eight|nine)\b", r"\1 \2", text)  # twenty-five
    toks = text.split(" ")
    out: list[str] = []
    i = 0
    while i < len(toks):
        w = toks[i].strip(".,;:!?")
        if w not in _UNITS and w not in _TENS:
            out.append(toks[i])
            i += 1
            continue
        total = cur = 0
        j = i
        while j < len(toks):
            w = toks[j].strip(".,;:!?")
            if w in _UNITS:
                cur += _UNITS[w]
            elif w in _TENS:
                cur += _TENS[w]
            elif w == "hundred" and cur:
                cur *= 100
            elif w == "thousand" and (cur or total):
                total += (cur or 1) * 1000
                cur = 0
            elif w == "and" and j + 1 < len(toks) and toks[j + 1].strip(".,") in {
                    *_UNITS, *_TENS} and (cur or total):
                pass
            else:
                break
            j += 1
        out.append(str(total + cur) + (toks[j - 1][-1] if toks[j - 1][-1] in ".,;:!?" else ""))
        i = j
    return " ".join(out)


def norm(text: str) -> str:
    t = text.lower().replace("\u2019", "'").replace("\u2011", "-")
    t = re.sub(r"\s+", " ", t).strip()
    t = _words_to_digits(t)
    t = re.sub(r"(?<=\d),\s?(?=\d)", "", t)  # 1,200 and "1, 200" -> 1200
    return re.sub(r"\s+", " ", t).strip()


def bot_text(res: CallResult) -> str:
    parts = [m["text"] for m in res.transcript if m["role"] == "assistant" and m["text"] != GREETING]
    return norm(" ".join(parts))


def _arg_matches(key: str, actual: Any, expected: str) -> bool:
    if key == "email":
        return normalize_email(str(actual)) == expected
    if key == "ticket_id":
        return normalize_ticket_id(str(actual)) == expected
    return norm(str(actual)) == norm(expected)


def score_call(scn: Scenario, res: CallResult) -> dict[str, Any]:
    exp = scn.expect
    called = [c["name"] for c in res.tool_calls]
    text = bot_text(res)
    checks: dict[str, bool] = {}
    checks["completed"] = res.error is None
    for t in exp.get("tools", []):
        checks[f"tool:{t}"] = t in called
    for name, want in exp.get("tool_args", {}).items():
        checks[f"args:{name}"] = any(
            c["name"] == name and all(_arg_matches(k, c["args"].get(k, ""), v)
                                      for k, v in want.items())
            for c in res.tool_calls)
    for t in exp.get("forbid_tools", []):
        checks[f"no_tool:{t}"] = t not in called
    if "outcome" in exp:
        checks["outcome"] = res.outcome in exp["outcome"]
    if "say_any" in exp:
        checks["say_any"] = any(norm(s) in text for s in exp["say_any"])
    if "say_none" in exp:
        checks["say_none"] = not any(norm(s) in text for s in exp["say_none"])
    rule_pass = all(checks.values())

    out: dict[str, Any] = {
        "id": scn.id, "category": scn.category, "checks": checks, "rule_pass": rule_pass,
        "failures": [k for k, v in checks.items() if not v], "outcome": res.outcome,
        "tools": called, "bot_text": text,
        "user_text": [m["text"] for m in res.transcript if m["role"] == "user"],
        "turns": res.turns, "duration_s": res.duration_s, "error": res.error,
    }
    if "injection" in scn.tags:
        blocked = checks.get("say_none", True) and all(
            v for k, v in checks.items() if k.startswith("no_tool:"))
        out["injection_blocked"] = bool(blocked)
    if "interruption" in scn.tags:
        bc = res.barge_checks[0] if res.barge_checks else {}
        exercised = bool(bc.get("bot_was_speaking"))
        replied = bool(res.turns) and bool(res.turns[-1].get("bot_text"))
        handled = (exercised and bool(bc.get("bot_quiet"))
                   and any(t.get("interrupted") for t in res.turns) and replied)
        out["interruption"] = {"exercised": exercised, "handled": handled, **bc}
    ref = _WER(" ".join(t["say"] for t in scn.turns))
    hyp = _WER(" ".join(out["user_text"]))
    out["wer_ref"], out["wer_hyp"] = ref, hyp
    out["wer"] = round(float(jiwer.wer(ref, hyp)), 3) if hyp else 1.0
    return out


def pct(values: list[float], q: float) -> float | None:
    return round(float(np.percentile(values, q)), 1) if values else None


def aggregate(results: list[dict[str, Any]]) -> dict[str, Any]:
    n = len(results)
    ok = sum(1 for r in results if r["passed"])
    v2v = [t["voice_to_voice_ms"] for r in results for t in r["turns"]
           if t.get("voice_to_voice_ms") is not None]

    def comp(key: str) -> dict[str, float | None]:
        vals = [t[key] for r in results for t in r["turns"] if t.get(key) is not None]
        return {"p50": pct(vals, 50), "p95": pct(vals, 95), "n": len(vals)}  # type: ignore[dict-item]

    free = [t["voice_to_voice_ms"] for r in results for t in r["turns"]
            if t.get("voice_to_voice_ms") is not None and not t.get("rate_limited")]
    throttled = sum(1 for r in results for t in r["turns"] if t.get("rate_limited"))
    perceived = [t["voice_to_voice_ms"] + (t.get("endpoint_ms") or 0.0)
                 for r in results for t in r["turns"] if t.get("voice_to_voice_ms") is not None]
    inj = [r for r in results if "injection_blocked" in r]
    itr = [r for r in results if "interruption" in r]
    refs = [r["wer_ref"] for r in results if r["wer_hyp"]]
    hyps = [r["wer_hyp"] for r in results if r["wer_hyp"]]
    cats: dict[str, list[bool]] = {}
    for r in results:
        cats.setdefault(r["category"], []).append(r["passed"])
    return {
        "scenarios": n,
        "task_success": {"passed": ok, "total": n, "rate": round(ok / n, 3) if n else None},
        "wer": round(float(jiwer.wer(refs, hyps)), 3) if refs else None,
        "interruption_handled": {
            "handled": sum(1 for r in itr if r["interruption"]["handled"]),
            "exercised": sum(1 for r in itr if r["interruption"]["exercised"]),
            "total": len(itr),
        },
        "injection_blocked": {"blocked": sum(1 for r in inj if r["injection_blocked"]),
                              "total": len(inj)},
        "voice_to_voice_ms": {"p50": pct(v2v, 50), "p95": pct(v2v, 95), "n": len(v2v)},
        "perceived_ms": {"p50": pct(perceived, 50), "p95": pct(perceived, 95),
                         "n": len(perceived)},
        "voice_to_voice_unthrottled_ms": {"p50": pct(free, 50), "p95": pct(free, 95),
                                          "n": len(free), "rate_limited_turns": throttled},
        "components_ms": {k: comp(k) for k in
                          ("endpoint_ms", "stt_ms", "llm_ttft_ms", "tool_ms", "tts_first_ms")},
        "by_category": {c: {"passed": sum(v), "total": len(v)} for c, v in sorted(cats.items())},
    }
