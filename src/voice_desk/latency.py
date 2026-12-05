"""Per-turn latency instrumentation as a Pipecat observer.

A turn starts at the VAD's end-of-speech event. Timestamps taken from frames passing through:
  vad_end -> STT final (TranscriptionFrame) -> LLM first token -> first TTS audio.
voice_to_voice_ms = vad_end -> first TTS audio byte (any, so a spoken filler counts).
"""

from __future__ import annotations

import time
from typing import Any

from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    BotStoppedSpeakingFrame,
    InterruptionFrame,
    LLMTextFrame,
    TranscriptionFrame,
    TTSAudioRawFrame,
    VADUserStartedSpeakingFrame,
    VADUserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import BaseObserver, FramePushed

from . import ratelimit
from .session import CallSession


def _ms(a: float | None, b: float | None) -> float | None:
    return None if a is None or b is None else round((b - a) * 1000, 1)


class LatencyObserver(BaseObserver):
    def __init__(self, session: CallSession) -> None:
        super().__init__()
        self.s = session
        self._seen: set[tuple[str, int]] = set()
        self._cur: dict[str, Any] | None = None
        self._bot_speaking = False

    def _first(self, kind: str, frame: Any) -> bool:
        key = (kind, frame.id)
        if key in self._seen:
            return False
        self._seen.add(key)
        return True

    async def on_push_frame(self, data: FramePushed) -> None:
        f = data.frame
        now = time.perf_counter()
        if isinstance(f, VADUserStoppedSpeakingFrame) and self._first("vadstop", f):
            await self._vad_stop(now, f)
        elif isinstance(f, VADUserStartedSpeakingFrame) and self._first("vadstart", f):
            if self._bot_speaking and self._cur is not None:
                self._cur["interrupted"] = True
                await self.s.emit("interrupted", turn=self.s.turn)
        elif isinstance(f, TranscriptionFrame) and self._first("stt", f):
            c = self._cur
            if c is not None:
                c.setdefault("_t_stt", now)
                c["user_text"] = (c.get("user_text", "") + " " + f.text).strip()
        elif isinstance(f, LLMTextFrame) and self._first("llm", f):
            c = self._cur
            if c is not None:
                c.setdefault("_t_llm", now)
        elif isinstance(f, TTSAudioRawFrame) and self._first("tts", f):
            await self._tts_audio(now)
        elif isinstance(f, BotStartedSpeakingFrame) and self._first("botstart", f):
            self._bot_speaking = True
            await self.s.emit("state", state="speaking")
        elif isinstance(f, BotStoppedSpeakingFrame) and self._first("botstop", f):
            self._bot_speaking = False
            await self.s.emit("state", state="listening")
        elif isinstance(f, InterruptionFrame) and self._first("intr", f):
            if self._bot_speaking and self._cur is not None:
                self._cur["interrupted"] = True

    async def _vad_stop(self, now: float, f: VADUserStoppedSpeakingFrame) -> None:
        stop_secs = float(getattr(f, "stop_secs", 0.0) or 0.0)
        c = self._cur
        if c is not None and "_t_audio" not in c:
            # user paused and continued: same turn, restart the clock
            c["_t_vad"] = now
            for k in ("_t_stt", "_t_llm"):  # timings of the abandoned attempt no longer apply
                c.pop(k, None)
            c["endpoint_ms"] = round(stop_secs * 1000, 1)
            return
        self._cur = {"_t_vad": now, "endpoint_ms": round(stop_secs * 1000, 1),
                     "interrupted": False, "tool_ms": 0.0}
        self.s.turns.append(self._cur)
        await self.s.emit("state", state="thinking")

    async def _tts_audio(self, now: float) -> None:
        c = self._cur
        if c is None or "_t_audio" in c or "_t_vad" not in c:
            return
        c["_t_audio"] = now
        t_vad, t_stt, t_llm = c["_t_vad"], c.get("_t_stt"), c.get("_t_llm")
        tool = c.get("tool_ms") or 0.0
        c["stt_ms"] = _ms(t_vad, t_stt)
        llm_total = _ms(t_stt, t_llm)
        c["llm_ttft_ms"] = None if llm_total is None else round(max(llm_total - tool, 0), 1)
        c["tts_first_ms"] = _ms(t_llm, now) if t_llm else None
        c["voice_to_voice_ms"] = _ms(t_vad, now)
        c["rate_limited"] = ratelimit.count_between(t_vad, now) > 0
        await self.s.emit(
            "latency", turn=self.s.turn, stt_ms=c["stt_ms"], llm_ms=c["llm_ttft_ms"],
            tts_ms=c["tts_first_ms"], tool_ms=tool or None, total_ms=c["voice_to_voice_ms"])


def clean_turns(turns: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{k: v for k, v in t.items() if not k.startswith("_")} for t in turns]
