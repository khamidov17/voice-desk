"""Runtime configuration, read from environment variables (and an optional .env file)."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from voice_desk.prompt import STT_HINT

ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", populate_by_name=True)

    # --- LLM (any OpenAI-compatible endpoint; default: local Ollama) ---
    llm_provider: str = "openai"  # openai (compatible) | anthropic
    llm_base_url: str = "http://localhost:11434/v1"
    llm_model: str = "qwen2.5:3b"
    llm_api_key: str = "ollama"
    anthropic_api_key: str = ""
    groq_api_key: str = ""  # used by the cloud eval config (Groq OpenAI-compatible endpoint)
    llm_extra: dict[str, Any] = Field(default_factory=dict)  # extra request fields, e.g. reasoning_effort
    llm_temperature: float = 0.3
    llm_max_tokens: int = 220

    # --- STT ---
    stt_provider: str = "local"  # local (faster-whisper) | deepgram
    whisper_model: str = "base.en"
    whisper_compute_type: str = "int8"
    stt_prompt: str = STT_HINT  # decoder prompt; empty string disables
    stt_trailing_silence_secs: float = 0.3  # silence appended to each segment before decoding
    deepgram_api_key: str = ""

    # --- TTS ---
    tts_provider: str = "kokoro"  # kokoro | cartesia
    kokoro_model: str = "kokoro-v1.0.int8.onnx"  # falls back to kokoro-v1.0.onnx if missing
    tts_first_clause: bool = True  # speak the first clause early (lower first-audio time)
    tts_first_clause_min_words: int = 5
    kokoro_voice: str = "af_heart"
    kokoro_speed: float = 1.05
    cartesia_api_key: str = ""
    cartesia_voice_id: str = ""

    # --- Turn taking ---
    vad_stop_secs: float = 0.2  # short: smart-turn decides whether the caller is really done
    vad_start_secs: float = 0.2
    smart_turn: bool = True  # Pipecat smart-turn v3 on top of VAD: no cut-ins on mid-sentence pauses
    allow_interruptions: bool = True
    tool_filler_after_ms: int = 700
    idle_timeout_secs: float = 120.0
    user_speech_timeout: float = 0.05
    llm_summary: bool = True  # post-call LLM summary (falls back to a heuristic)

    # --- Knowledge base ---
    kb_dir: Path = ROOT / "data" / "kb"
    kb_cache_dir: Path = ROOT / ".cache" / "kb"
    kb_embeddings: bool = True  # False: keyword score only (no model download)
    kb_embed_model: str = "BAAI/bge-small-en-v1.5"
    support_rag_url: str = ""  # optional: use the full support-rag service instead

    # --- Phone (Twilio Media Streams) ---
    public_url: str = ""  # public https URL of this server (e.g. an ngrok tunnel)
    twilio_account_sid: str = ""
    twilio_auth_token: str = ""

    # --- Storage ---
    db_path: Path = Field(default=ROOT / "data" / "voice_desk.db")
    models_dir: Path = ROOT / "models"

    @property
    def is_cloud(self) -> bool:
        return self.stt_provider != "local" or self.tts_provider != "kokoro" or (
            self.llm_provider == "anthropic" or "localhost" not in self.llm_base_url
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()
