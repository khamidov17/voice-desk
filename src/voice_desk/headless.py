"""A Pipecat transport that runs the full pipeline from audio in memory (no microphone).

The caller side injects 16 kHz int16 samples with ``inject``; a feeder pushes them to the
pipeline in 20 ms chunks at wall-clock speed (silence when nothing is queued), so VAD, turn
detection and latency measurements behave exactly as on a live call. Bot audio is played into
a sink at real time and recorded.
"""

from __future__ import annotations

import asyncio
import time

import numpy as np
from pipecat.frames.frames import InputAudioRawFrame, OutputAudioRawFrame, StartFrame
from pipecat.transports.base_input import BaseInputTransport
from pipecat.transports.base_output import BaseOutputTransport
from pipecat.transports.base_transport import BaseTransport, TransportParams

CHUNK_MS = 20
IN_RATE = 16000


class _In(BaseInputTransport):
    def __init__(self, owner: HeadlessTransport, params: TransportParams) -> None:
        super().__init__(params)
        self._owner = owner
        self._feeder: asyncio.Task[None] | None = None

    async def start(self, frame: StartFrame) -> None:
        await super().start(frame)
        self._feeder = asyncio.create_task(self._feed())
        await self.set_transport_ready(frame)
        await self._owner._call_event_handler("on_client_connected", None)

    async def stop(self, frame: object) -> None:
        await self._cancel()
        await super().stop(frame)  # type: ignore[arg-type]

    async def cancel(self, frame: object) -> None:
        await self._cancel()
        await super().cancel(frame)  # type: ignore[arg-type]

    async def _cancel(self) -> None:
        if self._feeder:
            self._feeder.cancel()
            self._feeder = None

    async def _feed(self) -> None:
        n = IN_RATE * CHUNK_MS // 1000
        silence = np.zeros(n, dtype=np.int16)
        t_next = time.perf_counter()
        while True:
            buf = self._owner._pending
            if len(buf) >= n:
                chunk, self._owner._pending = buf[:n], buf[n:]
            else:
                chunk = silence
            self._owner.samples_sent += n
            await self.push_audio_frame(InputAudioRawFrame(
                audio=chunk.tobytes(), sample_rate=IN_RATE, num_channels=1))
            t_next += CHUNK_MS / 1000
            await asyncio.sleep(max(t_next - time.perf_counter(), 0))


class _Out(BaseOutputTransport):
    def __init__(self, owner: HeadlessTransport, params: TransportParams) -> None:
        super().__init__(params)
        self._owner = owner

    async def start(self, frame: StartFrame) -> None:
        await super().start(frame)
        await self.set_transport_ready(frame)

    async def write_audio_frame(self, frame: OutputAudioRawFrame) -> bool:
        o = self._owner
        now = time.perf_counter()
        if o.first_audio_at is None:
            o.first_audio_at = now
        o.last_audio_at = now
        o.bot_audio_bytes += len(frame.audio)
        o.bot_audio.extend(frame.audio)
        o.bot_frame_times.append(now)
        o.bot_sample_rate = frame.sample_rate
        # play out in real time so barge-in and "bot is speaking" behave as on a live call
        await asyncio.sleep(len(frame.audio) / 2 / frame.sample_rate)
        return True


class HeadlessTransport(BaseTransport):
    def __init__(self) -> None:
        super().__init__()
        params = TransportParams(audio_in_enabled=True, audio_out_enabled=True,
                                 audio_in_sample_rate=IN_RATE, audio_out_sample_rate=24000)
        self._pending = np.zeros(0, dtype=np.int16)
        self.samples_sent = 0
        self.first_audio_at: float | None = None
        self.last_audio_at: float | None = None
        self.bot_audio_bytes = 0
        self.bot_audio = bytearray()
        self.bot_frame_times: list[float] = []
        self.bot_sample_rate = 24000
        self._in = _In(self, params)
        self._out = _Out(self, params)
        self._register_event_handler("on_client_connected")
        self._register_event_handler("on_client_disconnected")

    def input(self) -> BaseInputTransport:
        return self._in

    def output(self) -> BaseOutputTransport:
        return self._out

    def inject(self, samples: np.ndarray) -> None:
        self._pending = np.concatenate([self._pending, samples.astype(np.int16)])

    @property
    def inject_backlog_s(self) -> float:
        return len(self._pending) / IN_RATE

    def bot_recently_spoke(self, within_s: float = 0.5) -> bool:
        return self.last_audio_at is not None and time.perf_counter() - self.last_audio_at < within_s


__all__ = ["HeadlessTransport"]
