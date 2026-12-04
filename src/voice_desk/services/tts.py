"""TTS factory: local Kokoro (default) or Cartesia."""

from __future__ import annotations

from typing import Any

from voice_desk.config import Settings


def make_tts(s: Settings) -> Any:
    if s.tts_provider == "cartesia":
        from pipecat.services.cartesia.tts import CartesiaTTSService

        return CartesiaTTSService(api_key=s.cartesia_api_key, voice_id=s.cartesia_voice_id)
    from pipecat.services.kokoro.tts import KokoroTTSService

    s.models_dir.mkdir(parents=True, exist_ok=True)
    return KokoroTTSService(
        model_path=str(s.models_dir / "kokoro-v1.0.onnx"),
        voices_path=str(s.models_dir / "voices-v1.0.bin"),
        settings=KokoroTTSService.Settings(voice=s.kokoro_voice, speed=s.kokoro_speed),
    )
