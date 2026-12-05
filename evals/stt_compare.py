"""Compare faster-whisper models on the synthesized caller audio: WER and decode time.

    python -m evals.stt_compare base.en small.en distil-small.en
"""

from __future__ import annotations

import statistics
import sys
import time

import jiwer
import numpy as np

from evals.audio import render_turn
from evals.spec import load_scenarios
from voice_desk.prompt import STT_HINT

_NORM = jiwer.Compose([jiwer.ToLowerCase(), jiwer.RemovePunctuation(),
                       jiwer.RemoveMultipleSpaces(), jiwer.Strip()])


PROMPT = STT_HINT


def _entities(ref: str, hyp: str) -> tuple[int, int]:
    """(correct, total) for the email address and ticket id in a turn, judged after
    spoken-form normalisation."""
    from voice_desk.tools.normalize import extract_email, normalize_ticket_id

    good = total = 0
    want = extract_email(ref)
    if want:
        total += 1
        good += extract_email(hyp) == want
    tid = normalize_ticket_id(ref) if " R L Y " in f" {ref} " or "RLY" in ref else None
    if tid:
        total += 1
        good += normalize_ticket_id(hyp) == tid
    return good, total


def main(models: list[str]) -> None:
    from faster_whisper import WhisperModel

    items = []
    for s in load_scenarios():
        for t in s.turns:
            items.append((s.category, t["say"],
                          render_turn(t["say"], s.voice, s.speed, s.phone, s.snr_db)))
    print(f"{len(items)} caller turns")
    for name in models:
        if name.startswith("groq:"):
            _groq(name[5:], items)
            continue
        prompt = None
        if name.endswith("+prompt"):
            name, prompt = name[:-7], PROMPT
        model = WhisperModel(name, device="cpu", compute_type="int8")
        refs, hyps, times = [], [], []
        ent_good = ent_total = 0
        by_cat: dict[str, tuple[list[str], list[str]]] = {}
        for cat, ref, audio in items:
            pcm = audio.astype(np.float32) / 32768.0
            t0 = time.perf_counter()
            segs, _ = model.transcribe(pcm, language="en", beam_size=1,
                                       condition_on_previous_text=False, initial_prompt=prompt)
            hyp = " ".join(s.text.strip() for s in segs)
            g, n_ent = _entities(ref, hyp)
            ent_good, ent_total = ent_good + g, ent_total + n_ent
            times.append(time.perf_counter() - t0)
            refs.append(_NORM(ref))
            hyps.append(_NORM(hyp))
            r, h = by_cat.setdefault(cat, ([], []))
            r.append(_NORM(ref))
            h.append(_NORM(hyp))
        cats = {c: round(float(jiwer.wer(r, h)), 3) for c, (r, h) in by_cat.items()}
        print(f"{name}{'+prompt' if prompt else ''}: entities {ent_good}/{ent_total}  WER {jiwer.wer(refs, hyps):.3f}  decode p50 "
              f"{statistics.median(times):.2f}s  max {max(times):.2f}s  {cats}")
        del model


def _groq(model: str, items: list[tuple[str, str, np.ndarray]]) -> None:
    """Hosted Whisper on Groq (key from the settings loader, never printed)."""
    import io

    import httpx
    import soundfile as sf

    from voice_desk.config import get_settings

    key = get_settings().groq_api_key
    refs, hyps, times = [], [], []
    with httpx.Client(timeout=60) as client:
        for _, ref, audio in items:
            buf = io.BytesIO()
            sf.write(buf, audio, 16000, format="WAV", subtype="PCM_16")
            for _ in range(5):
                t0 = time.perf_counter()
                r = client.post("https://api.groq.com/openai/v1/audio/transcriptions",
                                headers={"Authorization": f"Bearer {key}"},
                                data={"model": model, "language": "en", "temperature": "0"},
                                files={"file": ("a.wav", buf.getvalue(), "audio/wav")})
                if r.status_code == 429:
                    time.sleep(float(r.headers.get("retry-after", 5)) + 1)
                    continue
                break
            times.append(time.perf_counter() - t0)
            r.raise_for_status()
            refs.append(_NORM(ref))
            hyps.append(_NORM(r.json()["text"]))
            time.sleep(3)
    print(f"groq:{model}: WER {jiwer.wer(refs, hyps):.3f}  latency p50 "
          f"{statistics.median(times):.2f}s  max {max(times):.2f}s")


if __name__ == "__main__":
    main(sys.argv[1:])
