"""The Pipecat graph: transport in -> STT -> user aggregator (VAD/turns) -> LLM -> TTS -> out.

Public entry point: ``build_pipeline(transport, settings, call_id, on_event=...)``. It wires the
services, tools, barge-in, latency instrumentation and call records, registers the transport's
connect/disconnect handlers (greeting, call finalization) and returns a PipelineWorker that the
caller runs with ``WorkerRunner().run(worker)``. The worker carries the call state as
``worker.voice_session``.
"""

from __future__ import annotations

import asyncio
import uuid
from functools import lru_cache
from typing import Any

import httpx
from loguru import logger
from pipecat.audio.vad.silero import SileroVADAnalyzer
from pipecat.audio.vad.vad_analyzer import VADParams
from pipecat.frames.frames import EndFrame, TTSSpeakFrame
from pipecat.pipeline.pipeline import Pipeline
from pipecat.pipeline.worker import PipelineParams, PipelineWorker
from pipecat.processors.aggregators.llm_context import LLMContext
from pipecat.processors.aggregators.llm_response_universal import (
    LLMContextAggregatorPair,
    LLMUserAggregatorParams,
)
from pipecat.turns.user_start import VADUserTurnStartStrategy
from pipecat.turns.user_stop import (
    SpeechTimeoutUserTurnStopStrategy,
    TurnAnalyzerUserTurnStopStrategy,
)
from pipecat.turns.user_turn_strategies import UserTurnStrategies

from .config import Settings, get_settings
from .kb import KBIndex
from .latency import LatencyObserver, clean_turns
from .prompt import GREETING, SYSTEM_PROMPT
from .services import make_llm, make_stt, make_tts
from .session import CallSession, EventSink
from .store import Store
from .tools import register_tools, tools_schema


@lru_cache(maxsize=4)
def _store_for(path: str) -> Store:
    return Store(path)


def get_store(settings: Settings) -> Store:
    return _store_for(str(settings.db_path))


@lru_cache(maxsize=2)
def _kb_for(kb_dir: str, emb: bool, cache: str, model: str) -> KBIndex:
    from pathlib import Path

    return KBIndex(Path(kb_dir), use_embeddings=emb, cache_dir=Path(cache), embed_model=model)


def get_kb(settings: Settings) -> KBIndex:
    return _kb_for(str(settings.kb_dir), settings.kb_embeddings, str(settings.kb_cache_dir),
                   settings.kb_embed_model)


def _turn_strategies(settings: Settings) -> UserTurnStrategies:
    start: list[Any] = [VADUserTurnStartStrategy(enable_interruptions=settings.allow_interruptions)]
    if settings.smart_turn:
        from pipecat.audio.turn.smart_turn.local_smart_turn_v3 import LocalSmartTurnAnalyzerV3

        stop: list[Any] = [TurnAnalyzerUserTurnStopStrategy(turn_analyzer=LocalSmartTurnAnalyzerV3())]
    else:
        stop = [SpeechTimeoutUserTurnStopStrategy(user_speech_timeout=settings.user_speech_timeout)]
    return UserTurnStrategies(start=start, stop=stop)


async def _llm_summary(settings: Settings, transcript: str) -> str | None:
    if settings.llm_provider != "openai" or not transcript:
        return None
    try:
        async with httpx.AsyncClient(timeout=20) as c:
            r = await c.post(
                f"{settings.llm_base_url.rstrip('/')}/chat/completions",
                headers={"Authorization": f"Bearer {settings.llm_api_key}"},
                json={"model": settings.llm_model, "max_tokens": 80, "temperature": 0,
                      "messages": [
                          {"role": "system", "content": "Summarize this support call in one "
                           "sentence: the caller's problem and what was done."},
                          {"role": "user", "content": transcript}]},
            )
            r.raise_for_status()
            return str(r.json()["choices"][0]["message"]["content"]).strip() or None
    except Exception:
        return None


async def finalize_call(session: CallSession) -> dict[str, Any]:
    """Persist the call record once and emit ``call_ended``."""
    if session.ended:
        return {}
    session.ended = True
    outcome = session.final_outcome()
    intent = session.detect_intent()
    summary = None
    if session.settings.llm_summary and any(t["role"] == "user" for t in session.transcript):
        summary = await _llm_summary(session.settings, session.transcript_text())
    summary = summary or session.heuristic_summary()
    turns = clean_turns(session.turns)
    session.store.finish_call(
        session.call_id, transcript=session.transcript, summary=summary, intent=intent,
        outcome=outcome, tool_calls=session.tool_calls, turns=turns)
    await session.emit("state", state="ended")
    await session.emit("call_ended", call_id=session.call_id, outcome=outcome, summary=summary)
    return {"outcome": outcome, "intent": intent, "summary": summary}


def build_pipeline(
    transport: Any,
    settings: Settings | None = None,
    call_id: str | None = None,
    *,
    on_event: EventSink | None = None,
    store: Store | None = None,
    kb: Any = None,
    stt: Any = None,
    llm: Any = None,
    tts: Any = None,
    greet: bool = True,
) -> PipelineWorker:
    """Build the voice pipeline for one call (services can be injected for tests/evals)."""
    settings = settings or get_settings()
    call_id = call_id or uuid.uuid4().hex[:12]
    store = store or get_store(settings)
    kb = kb if kb is not None else get_kb(settings)
    session = CallSession(call_id, settings, store, kb, on_event)
    store.start_call(call_id, {
        "stt": settings.stt_provider if stt is None else type(stt).__name__,
        "whisper": settings.whisper_model, "llm": settings.llm_model,
        "tts": settings.tts_provider, "vad_stop_secs": settings.vad_stop_secs,
        "smart_turn": settings.smart_turn})

    stt = stt or make_stt(settings)
    llm = llm or make_llm(settings)
    tts = tts or make_tts(settings)

    context = LLMContext(messages=[{"role": "system", "content": SYSTEM_PROMPT}],
                         tools=tools_schema())
    vad = SileroVADAnalyzer(params=VADParams(
        stop_secs=settings.vad_stop_secs, start_secs=settings.vad_start_secs))
    user_agg, assistant_agg = LLMContextAggregatorPair(
        context,
        user_params=LLMUserAggregatorParams(
            vad_analyzer=vad, user_turn_strategies=_turn_strategies(settings),
            user_idle_timeout=0),
    )

    pipeline = Pipeline([
        transport.input(), stt, user_agg, llm, tts, transport.output(), assistant_agg,
    ])
    worker = PipelineWorker(
        pipeline,
        params=PipelineParams(audio_in_sample_rate=16000, audio_out_sample_rate=24000,
                              enable_metrics=True),
        observers=[LatencyObserver(session)],
        idle_timeout_secs=settings.idle_timeout_secs,
        enable_rtvi=False,
    )
    worker.voice_session = session  # type: ignore[attr-defined]

    async def speak(text: str) -> None:
        await worker.queue_frame(TTSSpeakFrame(text))

    async def end() -> None:
        await worker.queue_frame(EndFrame())

    register_tools(llm, session, speak=speak, end=end)

    @user_agg.event_handler("on_user_turn_stopped")
    async def _user_done(aggregator: Any, strategy: Any, message: Any) -> None:
        text = (message.content or "").strip()
        session.add_transcript("user", text)
        if session.turns and text:
            session.turns[-1]["user_text"] = text
        await session.emit("transcript", role="user", text=text, final=True, turn=session.turn)

    @assistant_agg.event_handler("on_assistant_turn_stopped")
    async def _bot_done(aggregator: Any, message: Any) -> None:
        text = (message.content or "").strip()
        if not text:
            return
        session.add_transcript("assistant", text)
        for t in reversed(session.turns):
            if "bot_text" not in t:
                t["bot_text"] = text
                if getattr(message, "interrupted", False):
                    t["interrupted"] = True
                break
        await session.emit("transcript", role="assistant", text=text, final=True,
                           turn=session.turn)

    @transport.event_handler("on_client_connected")
    async def _connected(*_: Any) -> None:
        await session.emit("state", state="listening")
        if greet:
            await speak(GREETING)

    @transport.event_handler("on_client_disconnected")
    async def _disconnected(*_: Any) -> None:
        await worker.cancel()

    @worker.event_handler("on_pipeline_finished")
    async def _finished(*_: Any) -> None:
        await finalize_call(session)

    logger.info(f"call {call_id}: pipeline built")
    return worker


__all__ = ["build_pipeline", "finalize_call", "get_kb", "get_store", "asyncio"]
