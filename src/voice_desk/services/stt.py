"""STT factory: local faster-whisper (default) or Deepgram.

Pipecat's bundled Whisper service imports mlx-whisper at module load on Apple Silicon, which
drags in a large dependency tree. This thin segmented service talks to faster-whisper directly,
so it works the same on macOS and Linux.
"""

from __future__ import annotations

import asyncio
from collections.abc import AsyncGenerator
from typing import Any

import numpy as np
from loguru import logger
from pipecat.frames.frames import Frame, TranscriptionFrame
from pipecat.services.settings import STTSettings
from pipecat.services.stt_service import SegmentedSTTService
from pipecat.transcriptions.language import Language
from pipecat.utils.time import time_now_iso8601

from voice_desk.config import Settings
from voice_desk.prompt import STT_HINT  # noqa: F401


class LocalWhisperSTT(SegmentedSTTService):
    """VAD-segmented speech-to-text with faster-whisper (int8 on CPU by default)."""

    def __init__(self, *, model: str = "base.en", compute_type: str = "int8",
                 device: str = "cpu", no_speech_prob: float = 0.6,
                 initial_prompt: str | None = None, **kwargs: Any) -> None:
        super().__init__(settings=STTSettings(model=model, language=Language.EN), **kwargs)
        from faster_whisper import WhisperModel

        logger.debug(f"loading faster-whisper {model} ({compute_type})")
        self._model = WhisperModel(model, device=device, compute_type=compute_type)
        self._no_speech_prob = no_speech_prob
        self._initial_prompt = initial_prompt

    @property
    def wants_wav_segments(self) -> bool:
        return False

    @property
    def segment_sample_rate(self) -> int:
        return 16000

    def can_generate_metrics(self) -> bool:
        return True

    async def run_stt(self, audio: bytes) -> AsyncGenerator[Frame, None]:
        await self.start_processing_metrics()
        pcm = np.frombuffer(audio, dtype=np.int16).astype(np.float32) / 32768.0
        model = self._model
        prompt = self._initial_prompt

        def transcribe() -> list[Any]:
            segments, _ = model.transcribe(
                pcm, language="en", beam_size=1, condition_on_previous_text=False,
                initial_prompt=prompt)
            return list(segments)

        segments = await asyncio.to_thread(transcribe)
        text = " ".join(s.text.strip() for s in segments
                        if s.no_speech_prob < self._no_speech_prob).strip()
        await self.stop_processing_metrics()
        if text:
            yield TranscriptionFrame(text, self._user_id, time_now_iso8601(), Language.EN)


def make_stt(s: Settings) -> Any:
    if s.stt_provider == "deepgram":
        from pipecat.services.deepgram.stt import DeepgramSTTService

        return DeepgramSTTService(api_key=s.deepgram_api_key)
    return LocalWhisperSTT(model=s.whisper_model, compute_type=s.whisper_compute_type,
                           trailing_silence_secs=s.stt_trailing_silence_secs,
                           initial_prompt=s.stt_prompt or None)
