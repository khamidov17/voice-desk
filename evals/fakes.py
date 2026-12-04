"""Deterministic stand-ins used by the CI subset: scripted LLM, recorded STT, silent TTS.

The LLM is a tiny OpenAI-compatible HTTP server, so the real Pipecat LLM service, tool
registration and function-calling path are exercised. Only the model's choices are scripted.
"""

from __future__ import annotations

import asyncio
import json
import time
from collections.abc import AsyncGenerator
from typing import Any

import numpy as np
import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from pipecat.frames.frames import Frame, TranscriptionFrame, TTSAudioRawFrame
from pipecat.services.settings import STTSettings, TTSSettings
from pipecat.services.stt_service import SegmentedSTTService
from pipecat.services.tts_service import TTSService
from pipecat.transcriptions.language import Language
from pipecat.utils.time import time_now_iso8601


def _chunk(delta: dict[str, Any], finish: str | None = None) -> str:
    body = {"id": "chatcmpl-fake", "object": "chat.completion.chunk", "created": int(time.time()),
            "model": "fake", "choices": [{"index": 0, "delta": delta, "finish_reason": finish}]}
    return f"data: {json.dumps(body)}\n\n"


class FakeLLMServer:
    """Replies from a per-turn script: ``script[user_turn][tool_round]``.

    A step is ``{tool, args}`` or ``{say}``. The position is derived from the request itself
    (number of user messages, number of tool results since the last one), so repeated or
    re-ordered requests still get the right step.
    """

    def __init__(self, script: list[list[dict[str, Any]]]) -> None:
        self.script = script
        self.requests = 0
        self.app = FastAPI()
        self.app.post("/v1/chat/completions")(self._completions)
        self._server: uvicorn.Server | None = None
        self._task: asyncio.Task[None] | None = None
        self.base_url = ""

    def _step(self, messages: list[dict[str, Any]]) -> dict[str, Any]:
        users = [i for i, m in enumerate(messages) if m.get("role") == "user"]
        turn = len(users)
        rounds = sum(1 for m in messages[users[-1] + 1:] if m.get("role") == "tool") if users else 0
        steps = self.script[turn - 1] if 0 < turn <= len(self.script) else []
        if rounds < len(steps):
            return steps[rounds]
        return {"say": "Okay."}

    async def _completions(self, request: Request) -> StreamingResponse:
        body = await request.json()
        self.requests += 1
        step = self._step(body.get("messages", []))

        async def gen() -> AsyncGenerator[str, None]:
            yield _chunk({"role": "assistant", "content": ""})
            if "tool" in step:
                call = {"index": 0, "id": f"call_{self.requests}", "type": "function",
                        "function": {"name": step["tool"], "arguments": json.dumps(step["args"])}}
                yield _chunk({"tool_calls": [call]})
                yield _chunk({}, "tool_calls")
            else:
                words = step["say"].split(" ")
                for i, w in enumerate(words):
                    yield _chunk({"content": w + (" " if i < len(words) - 1 else "")})
                    await asyncio.sleep(0.01)
                yield _chunk({}, "stop")
            yield "data: [DONE]\n\n"

        return StreamingResponse(gen(), media_type="text/event-stream")

    async def start(self) -> str:
        cfg = uvicorn.Config(self.app, host="127.0.0.1", port=0, log_level="error")
        self._server = uvicorn.Server(cfg)
        self._task = asyncio.create_task(self._server.serve())
        while not self._server.started:
            await asyncio.sleep(0.02)
        port = self._server.servers[0].sockets[0].getsockname()[1]
        self.base_url = f"http://127.0.0.1:{port}/v1"
        return self.base_url

    async def stop(self) -> None:
        if self._server:
            self._server.should_exit = True
        if self._task:
            await self._task


class RecordedSTT(SegmentedSTTService):
    """Returns pre-recorded transcripts (one per detected speech segment, in order)."""

    def __init__(self, transcripts: list[str], **kwargs: Any) -> None:
        super().__init__(settings=STTSettings(model="recorded", language=Language.EN), **kwargs)
        self._queue = list(transcripts)

    @property
    def wants_wav_segments(self) -> bool:
        return False

    @property
    def segment_sample_rate(self) -> int:
        return 16000

    def can_generate_metrics(self) -> bool:
        return True

    async def run_stt(self, audio: bytes) -> AsyncGenerator[Frame, None]:
        if self._queue:
            text = self._queue.pop(0)
            yield TranscriptionFrame(text, self._user_id, time_now_iso8601(), Language.EN)


class SilentTTS(TTSService):
    """Emits a quiet tone whose length follows the text, so playback timing is realistic."""

    def __init__(self, sec_per_word: float = 0.25, **kwargs: Any) -> None:
        super().__init__(push_start_frame=True, push_stop_frames=True,
                         settings=TTSSettings(model=None, voice=None, language=None), **kwargs)
        self._spw = sec_per_word

    def can_generate_metrics(self) -> bool:
        return True

    async def run_tts(self, text: str, context_id: str) -> AsyncGenerator[Frame, None]:
        rate = 24000
        n = int(rate * max(0.3, len(text.split()) * self._spw))
        t = np.arange(n) / rate
        pcm = (0.02 * np.sin(2 * np.pi * 220 * t) * 32767).astype(np.int16)
        step = rate // 5
        for i in range(0, n, step):
            yield TTSAudioRawFrame(audio=pcm[i:i + step].tobytes(), sample_rate=rate,
                                   num_channels=1, context_id=context_id)
