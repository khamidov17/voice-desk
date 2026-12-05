"""TTS factory: local Kokoro (default) or Cartesia.

Two things make local Kokoro start speaking sooner:
- the int8 quantized model when present (about 1.6x faster synthesis on CPU);
- the first chunk of each reply is cut at the first comma/colon once it has a few words, so the
  speaker starts on a short clause while the rest of the sentence is still being generated.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from pipecat.services.kokoro.tts import KokoroTTSService
from pipecat.utils.text.base_text_aggregator import Aggregation
from pipecat.utils.text.simple_text_aggregator import SimpleTextAggregator

from voice_desk.config import Settings

_CLAUSE_END = ",;:"


class FirstClauseAggregator(SimpleTextAggregator):
    """Sentence aggregator that releases the first clause of a reply early."""

    def __init__(self, min_words: int = 5, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._min_words = min_words
        self._first = True

    async def aggregate(self, text: str) -> AsyncIterator[Aggregation]:
        async for agg in super().aggregate(text):
            self._first = False
            yield agg
        if self._first and text and text.rstrip()[-1:] in _CLAUSE_END:
            buf = self._text.strip()
            # never cut inside a number such as "1,200"; the next token may continue it
            if len(buf.split()) >= self._min_words and buf[-2:-1].isalpha():
                self._text = ""
                self._first = False
                yield Aggregation(text=buf, type=self.text.type)

    async def flush(self) -> Aggregation | None:
        self._first = True
        return await super().flush()

    async def reset(self) -> None:
        self._first = True
        await super().reset()

    async def handle_interruption(self) -> None:
        self._first = True
        await super().handle_interruption()


class FastKokoroTTSService(KokoroTTSService):
    def __init__(self, *, first_clause: bool = True, first_clause_min_words: int = 5,
                 **kwargs: Any) -> None:
        super().__init__(**kwargs)
        if first_clause:
            self._text_aggregator = FirstClauseAggregator(
                min_words=first_clause_min_words,
                aggregation_type=self._text_aggregation_mode,
                language=self._text_aggregator.language)
        # the first synthesis call pays ONNX session set-up; do it before the caller hears us
        try:
            self._kokoro.create("Hello.", voice=str(getattr(self._settings, "voice", "af_heart")), lang="en-us")
        except Exception:
            pass


def make_tts(s: Settings) -> Any:
    if s.tts_provider == "cartesia":
        from pipecat.services.cartesia.tts import CartesiaTTSService

        return CartesiaTTSService(api_key=s.cartesia_api_key, voice_id=s.cartesia_voice_id)
    s.models_dir.mkdir(parents=True, exist_ok=True)
    model = s.models_dir / s.kokoro_model
    if not model.exists():
        model = s.models_dir / "kokoro-v1.0.onnx"
    return FastKokoroTTSService(
        model_path=str(model),
        voices_path=str(s.models_dir / "voices-v1.0.bin"),
        first_clause=s.tts_first_clause,
        first_clause_min_words=s.tts_first_clause_min_words,
        settings=KokoroTTSService.Settings(voice=s.kokoro_voice, speed=s.kokoro_speed),
    )
