"""STT factory: local faster-whisper (default) or Deepgram."""

from __future__ import annotations

from typing import Any

from voice_desk.config import Settings


def make_stt(s: Settings) -> Any:
    if s.stt_provider == "deepgram":
        from pipecat.services.deepgram.stt import DeepgramSTTService

        return DeepgramSTTService(api_key=s.deepgram_api_key)
    from pipecat.services.whisper.stt import WhisperSTTService

    return WhisperSTTService(
        device="cpu",
        compute_type=s.whisper_compute_type,
        settings=WhisperSTTService.Settings(model=s.whisper_model),
    )
