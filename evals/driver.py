"""Drive one scripted call through the real pipeline from audio, no microphone.

``run_call`` plays caller audio into a HeadlessTransport in real time, waits for the agent to
answer (or, for barge-in turns, speaks over it), and returns everything the scorer needs: the
stored call record, tool calls, per-turn latencies and the agent's reply audio.
"""

from __future__ import annotations

import asyncio
import time
from dataclasses import dataclass, field
from typing import Any

import numpy as np
from pipecat.frames.frames import (
    EndFrame,
    LLMFullResponseEndFrame,
    LLMFullResponseStartFrame,
)
from pipecat.observers.base_observer import BaseObserver, FramePushed
from pipecat.pipeline.runner import PipelineRunner

from voice_desk.config import Settings
from voice_desk.headless import CHUNK_MS, IN_RATE, HeadlessTransport
from voice_desk.pipeline import build_pipeline, finalize_call
from voice_desk.store import Store

LEAD_S = 0.3
TAIL_S = 1.2  # silence after caller speech so the VAD can close the turn


@dataclass
class CallerTurn:
    audio: np.ndarray  # int16, 16 kHz
    barge_in: bool = False  # speak while the agent is still talking
    barge_delay_s: float = 1.0  # how long after the agent starts to cut in


@dataclass
class CallResult:
    call_id: str
    outcome: str
    intent: str
    summary: str
    transcript: list[dict[str, Any]]
    tool_calls: list[dict[str, Any]]
    turns: list[dict[str, Any]]
    tickets: list[dict[str, Any]]
    bot_audio: np.ndarray  # int16, 24 kHz
    barge_checks: list[dict[str, Any]] = field(default_factory=list)
    duration_s: float = 0.0
    error: str | None = None


class _LLMActivity(BaseObserver):
    def __init__(self) -> None:
        super().__init__()
        self.depth = 0
        self._seen: set[int] = set()

    async def on_push_frame(self, data: FramePushed) -> None:
        f = data.frame
        if f.id in self._seen:
            return
        if isinstance(f, LLMFullResponseStartFrame):
            self._seen.add(f.id)
            self.depth += 1
        elif isinstance(f, LLMFullResponseEndFrame):
            self._seen.add(f.id)
            self.depth = max(self.depth - 1, 0)


async def _until(cond: Any, timeout: float, poll: float = 0.05) -> bool:
    end = time.perf_counter() + timeout
    while time.perf_counter() < end:
        if cond():
            return True
        await asyncio.sleep(poll)
    return False


async def run_call(
    turns: list[CallerTurn],
    settings: Settings,
    *,
    stt: Any = None,
    llm: Any = None,
    tts: Any = None,
    kb: Any = None,
    call_id: str | None = None,
    reply_timeout: float = 60.0,
    store: Store | None = None,
) -> CallResult:
    t_start = time.perf_counter()
    store = store or Store(":memory:")
    transport = HeadlessTransport()
    worker = build_pipeline(transport, settings, call_id, store=store, kb=kb, stt=stt,
                            llm=llm, tts=tts)
    session = worker.voice_session  # type: ignore[attr-defined]
    activity = _LLMActivity()
    worker.add_observer(activity)
    runner_task = asyncio.create_task(PipelineRunner(handle_sigint=False).run(worker))
    error: str | None = None
    barge_checks: list[dict[str, Any]] = []

    def pending_tool() -> bool:
        return any("result" not in c for c in session.tool_calls)

    def settled(quiet_s: float) -> bool:
        if runner_task.done():
            return True
        if activity.depth > 0 or pending_tool() or transport.inject_backlog_s > 0:
            return False
        last = transport.last_audio_at
        return last is not None and time.perf_counter() - last > quiet_s

    try:
        # greeting
        await _until(lambda: runner_task.done() or settled(0.8), reply_timeout)
        for idx, turn in enumerate(turns):
            if runner_task.done():
                break
            n_frames_before = len(transport.bot_frame_times)
            if turn.barge_in:
                started = await _until(
                    lambda: runner_task.done() or transport.bot_recently_spoke(0.3), 30)
                if not started:
                    break
                await asyncio.sleep(turn.barge_delay_s)
                still_speaking = transport.bot_recently_spoke(0.3)
            else:
                still_speaking = False
            t_inject = time.perf_counter()
            lead = np.zeros(int(LEAD_S * IN_RATE), dtype=np.int16)
            tail = np.zeros(int(TAIL_S * IN_RATE), dtype=np.int16)
            body = np.concatenate([lead, turn.audio, tail])
            chunk = IN_RATE * CHUNK_MS // 1000
            body = np.pad(body, (0, -len(body) % chunk))  # whole chunks only
            transport.inject(body)
            speech_end = t_inject + LEAD_S + len(turn.audio) / IN_RATE
            if turn.barge_in:
                # the agent should go quiet while the caller is still talking
                await asyncio.sleep(1.5)
                last = transport.last_audio_at or 0.0
                barge_checks.append({
                    "bot_was_speaking": still_speaking,
                    "bot_silent_after_s": round(
                        max(0.0, min(time.perf_counter(), speech_end) - max(last, t_inject)), 2),
                    "bot_quiet": time.perf_counter() - last > 0.3,
                })
            await _until(lambda: runner_task.done() or transport.inject_backlog_s == 0, 120)
            # wait for a new reply to start, then for it to finish
            await _until(
                lambda nb=n_frames_before, se=speech_end: runner_task.done()
                or (len(transport.bot_frame_times) > nb and transport.bot_frame_times[-1] > se),
                reply_timeout)
            if idx + 1 < len(turns) and turns[idx + 1].barge_in:
                continue  # the next turn cuts in while this reply is still playing
            await _until(lambda: settled(1.0), reply_timeout)
        if not runner_task.done():
            await asyncio.sleep(0.5)
            await worker.queue_frame(EndFrame())
            try:
                await asyncio.wait_for(asyncio.shield(runner_task), 15)
            except TimeoutError:
                pass  # slow shutdown is not a call failure; cancelled below
    except TimeoutError:
        error = "timeout"
    except Exception as e:
        error = f"{type(e).__name__}: {e}"
    finally:
        if not runner_task.done():
            await worker.cancel()
            try:
                await asyncio.wait_for(runner_task, 10)
            except Exception:
                runner_task.cancel()

    info = await finalize_call(session)
    if not info:  # already finalized by the pipeline-finished handler
        row = store.get_call(session.call_id) or {}
        info = {"outcome": row.get("outcome") or session.final_outcome(),
                "intent": row.get("intent") or session.detect_intent(),
                "summary": row.get("summary") or ""}
    row = store.get_call(session.call_id) or {}
    db_turns = row.get("turns", [])
    for t, live in zip(db_turns, session.turns, strict=False):
        t["rate_limited"] = bool(live.get("rate_limited"))  # not stored in the DB
    return CallResult(
        call_id=session.call_id,
        outcome=info["outcome"], intent=info["intent"], summary=info["summary"],
        transcript=session.transcript, tool_calls=session.tool_calls,
        turns=db_turns,
        tickets=store.list_tickets(),
        bot_audio=np.frombuffer(bytes(transport.bot_audio), dtype=np.int16).copy(),
        barge_checks=barge_checks, duration_s=round(time.perf_counter() - t_start, 1),
        error=error,
    )
