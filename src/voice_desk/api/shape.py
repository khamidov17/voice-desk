"""Normalise rows from voice_desk.store into the REST shapes in docs/events.md."""

from __future__ import annotations

import statistics
from datetime import UTC, datetime
from typing import Any


def iso(ts: float | str | None) -> str | None:
    if ts is None:
        return None
    if isinstance(ts, str):
        return ts
    return datetime.fromtimestamp(ts, UTC).isoformat()


def _num(v: Any) -> float:
    return float(v) if v is not None else 0.0


def latency_row(t: dict[str, Any]) -> dict[str, Any]:
    return {
        "turn": int(t.get("idx", 0)) + 1,
        "stt_ms": _num(t.get("stt_ms")),
        "llm_ms": _num(t.get("llm_ttft_ms")),
        "tts_ms": _num(t.get("tts_first_ms")),
        "tool_ms": _num(t.get("tool_ms")) or None,
        "total_ms": _num(t.get("voice_to_voice_ms")),
    }


def call_summary(c: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": c["id"],
        "started_at": iso(c.get("started_at")),
        "ended_at": iso(c.get("ended_at")),
        "outcome": c.get("outcome"),
        "intent": c.get("intent"),
        "summary": c.get("summary"),
        "turns": c.get("turns") if isinstance(c.get("turns"), int) else len(c.get("turns") or []),
        "p50_ms": c.get("avg_v2v_ms"),
    }


def call_detail(c: dict[str, Any]) -> dict[str, Any]:
    turns = c.get("turns") or []
    lat = [latency_row(t) for t in turns if t.get("voice_to_voice_ms") is not None]
    out = call_summary({**c, "turns": len(turns)})
    if lat:
        out["p50_ms"] = statistics.median(row["total_ms"] for row in lat)
    out["transcript"] = c.get("transcript") or []
    out["latencies"] = lat
    out["tool_calls"] = c.get("tool_calls") or []
    return out


def ticket(t: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": t["id"],
        "email": t["email"],
        "summary": t["summary"],
        "priority": t.get("priority", "normal"),
        "status": t.get("status", "open"),
        "created_at": iso(t.get("created_at")),
    }
