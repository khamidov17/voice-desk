"""Glue between transports and the Pipecat pipeline built in voice_desk.pipeline."""

from __future__ import annotations

import inspect
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from loguru import logger

EventSink = Callable[[dict[str, Any]], None]
# runner(transport, call_id, on_event, channel) runs one call to completion
CallRunner = Callable[[Any, str, EventSink, str], Awaitable[None]]


def new_call_id() -> str:
    return "c-" + uuid.uuid4().hex[:8]


async def default_runner(transport: Any, call_id: str, on_event: EventSink, channel: str) -> None:
    """Build the CORE pipeline for this transport and run it until the call ends."""
    from pipecat.pipeline.runner import PipelineRunner

    from voice_desk import pipeline as core

    kwargs: dict[str, Any] = {"call_id": call_id, "on_event": on_event, "channel": channel}
    params = inspect.signature(core.build_pipeline).parameters
    accepted = {k: v for k, v in kwargs.items() if k in params}
    built = core.build_pipeline(transport, **accepted)
    task = await built if inspect.isawaitable(built) else built
    logger.info(f"call {call_id} started ({channel})")
    await PipelineRunner(handle_sigint=False).run(task)
    logger.info(f"call {call_id} finished")
