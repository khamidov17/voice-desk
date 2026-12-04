"""Caller audio synthesis: local Kokoro voices + noise + telephone band-pass (8 kHz)."""

from __future__ import annotations

import hashlib
from functools import lru_cache
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal

ROOT = Path(__file__).resolve().parents[1]
AUDIO_DIR = ROOT / "evals" / "audio"
RATE = 16000

VOICES = {  # name -> (kokoro voice, lang)
    "us_f": ("af_heart", "en-us"),
    "us_m": ("am_michael", "en-us"),
    "us_f2": ("af_bella", "en-us"),
    "gb_f": ("bf_emma", "en-gb"),
    "gb_m": ("bm_george", "en-gb"),
}


@lru_cache(maxsize=1)
def _kokoro():  # type: ignore[no-untyped-def]
    from kokoro_onnx import Kokoro

    m = ROOT / "models"
    return Kokoro(str(m / "kokoro-v1.0.onnx"), str(m / "voices-v1.0.bin"))


def synth(text: str, voice: str = "us_f", speed: float = 1.0) -> np.ndarray:
    """Return float32 mono audio at 16 kHz."""
    v, lang = VOICES[voice]
    samples, sr = _kokoro().create(text, voice=v, speed=speed, lang=lang)
    return signal.resample_poly(samples, RATE, sr).astype(np.float32)


def telephone(x: np.ndarray) -> np.ndarray:
    """Band-limit to 300-3400 Hz at 8 kHz, then back to 16 kHz."""
    x8 = signal.resample_poly(x, 8000, RATE)
    sos = signal.butter(4, [300, 3400], btype="band", fs=8000, output="sos")
    x8 = signal.sosfilt(sos, x8)
    return signal.resample_poly(x8, RATE, 8000).astype(np.float32)


def add_noise(x: np.ndarray, snr_db: float, seed: int = 0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    p = float(np.mean(x**2)) + 1e-9
    # pink-ish noise: low-passed white plus hum
    n = rng.standard_normal(len(x)).astype(np.float32)
    b, a = signal.butter(1, 0.3)
    n = signal.lfilter(b, a, n).astype(np.float32)
    t = np.arange(len(x)) / RATE
    n += 0.4 * np.sin(2 * np.pi * 50 * t).astype(np.float32)
    n *= np.sqrt(p / (10 ** (snr_db / 10)) / (float(np.mean(n**2)) + 1e-9))
    return (x + n).astype(np.float32)


def render_turn(text: str, voice: str = "us_f", speed: float = 1.0, phone: bool = True,
                snr_db: float | None = None) -> np.ndarray:
    """Synthesize a caller line and return int16 samples, cached on disk."""
    key = hashlib.sha1(f"{text}|{voice}|{speed}|{phone}|{snr_db}".encode()).hexdigest()[:16]
    path = AUDIO_DIR / f"{key}.wav"
    if path.exists():
        data, _ = sf.read(path, dtype="int16")
        return np.asarray(data)
    x = synth(text, voice, speed)
    if phone:
        x = telephone(x)
    if snr_db is not None:
        x = add_noise(x, snr_db, seed=int(key[:6], 16))
    x = x / max(float(np.max(np.abs(x))), 1e-6) * 0.7
    out = (x * 32767).astype(np.int16)
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    sf.write(path, out, RATE)
    return out
