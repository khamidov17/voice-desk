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

_NORM = jiwer.Compose([jiwer.ToLowerCase(), jiwer.RemovePunctuation(),
                       jiwer.RemoveMultipleSpaces(), jiwer.Strip()])


def main(models: list[str]) -> None:
    from faster_whisper import WhisperModel

    items = []
    for s in load_scenarios():
        for t in s.turns:
            items.append((s.category, t["say"],
                          render_turn(t["say"], s.voice, s.speed, s.phone, s.snr_db)))
    print(f"{len(items)} caller turns")
    for name in models:
        model = WhisperModel(name, device="cpu", compute_type="int8")
        refs, hyps, times = [], [], []
        by_cat: dict[str, tuple[list[str], list[str]]] = {}
        for cat, ref, audio in items:
            pcm = audio.astype(np.float32) / 32768.0
            t0 = time.perf_counter()
            segs, _ = model.transcribe(pcm, language="en", beam_size=1,
                                       condition_on_previous_text=False)
            hyp = " ".join(s.text.strip() for s in segs)
            times.append(time.perf_counter() - t0)
            refs.append(_NORM(ref))
            hyps.append(_NORM(hyp))
            r, h = by_cat.setdefault(cat, ([], []))
            r.append(_NORM(ref))
            h.append(_NORM(hyp))
        cats = {c: round(float(jiwer.wer(r, h)), 3) for c, (r, h) in by_cat.items()}
        print(f"{name}: WER {jiwer.wer(refs, hyps):.3f}  decode p50 "
              f"{statistics.median(times):.2f}s  max {max(times):.2f}s  {cats}")
        del model


if __name__ == "__main__":
    main(sys.argv[1:])
