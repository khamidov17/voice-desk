"""One-call smoke run: synthesize a caller line, push it through the whole local pipeline."""

from __future__ import annotations

import argparse
import asyncio
import json

import soundfile as sf

from evals.audio import RATE, render_turn
from evals.driver import CallerTurn, run_call
from voice_desk.config import Settings


async def main(text: str, out: str) -> None:
    audio = render_turn(text, "us_f", phone=True)
    res = await run_call([CallerTurn(audio)], Settings())
    sf.write(out, res.bot_audio, 24000)
    print(json.dumps({
        "outcome": res.outcome, "intent": res.intent, "error": res.error,
        "transcript": res.transcript, "tools": [t["name"] for t in res.tool_calls],
        "turns": res.turns, "reply_audio_s": round(len(res.bot_audio) / 24000, 1),
        "caller_audio_s": round(len(audio) / RATE, 1), "duration_s": res.duration_s}, indent=2))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("text", nargs="?", default="How do I export my workspace data?")
    ap.add_argument("--out", default="/tmp/voice_desk_reply.wav")
    a = ap.parse_args()
    asyncio.run(main(a.text, a.out))
