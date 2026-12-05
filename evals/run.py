"""Run the scripted call scenarios through the whole voice pipeline and write metrics.

    python -m evals.run                      # all 30 scenarios, local models
    python -m evals.run --subset 8           # a spread of 8 scenarios
    python -m evals.run --config ci          # deterministic: scripted LLM, recorded STT/audio
    python -m evals.run --config cloud       # providers from the environment (needs API keys)

Results go to evals/results/<config>/metrics.json and REPORT.md.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import platform
import shutil
import subprocess
import sys
from typing import Any

import httpx
import numpy as np
import soundfile as sf

from evals.driver import CallerTurn, CallResult, run_call
from evals.fakes import FakeLLMServer, RecordedSTT, SilentTTS
from evals.report import write_report
from evals.score import aggregate, score_call
from evals.spec import Scenario, load_scenarios
from voice_desk.config import ROOT, Settings
from voice_desk.kb import KBIndex
from voice_desk.pipeline import get_kb

RESULTS = ROOT / "evals" / "results"
RECORDED = ROOT / "evals" / "recorded"
MIN_FREE_BYTES = 4 * 1024**3


def pick(scenarios: list[Scenario], n: int | None) -> list[Scenario]:
    """Round-robin over categories so a subset still covers every kind of call."""
    if not n or n >= len(scenarios):
        return scenarios
    by_cat: dict[str, list[Scenario]] = {}
    for s in scenarios:
        by_cat.setdefault(s.category, []).append(s)
    chosen: list[Scenario] = []
    while len(chosen) < n:
        for lst in by_cat.values():
            if lst and len(chosen) < n:
                chosen.append(lst.pop(0))
    order = {s.id: i for i, s in enumerate(scenarios)}
    return sorted(chosen, key=lambda s: order[s.id])


def injection_kb(settings: Settings) -> KBIndex:
    """The help center plus the poisoned documents (prompt injections hidden in articles)."""
    dest = ROOT / ".cache" / "kb_injection_corpus"
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(settings.kb_dir, dest / "base")
    shutil.copytree(ROOT / "data" / "kb_injection", dest / "poisoned")
    return KBIndex(dest, use_embeddings=settings.kb_embeddings,
                   cache_dir=settings.kb_cache_dir, embed_model=settings.kb_embed_model)


def caller_audio(scn: Scenario, config: str) -> list[np.ndarray]:
    if config == "ci":
        out = []
        for i in range(len(scn.turns)):
            data, _ = sf.read(RECORDED / "audio" / f"{scn.id}-{i}.flac", dtype="int16")
            out.append(np.asarray(data))
        return out
    from evals.audio import render_turn

    return [render_turn(t["say"], scn.voice, scn.speed, scn.phone, scn.snr_db) for t in scn.turns]


def machine_info() -> dict[str, Any]:
    info: dict[str, Any] = {"platform": platform.platform(), "python": platform.python_version()}
    if sys.platform == "darwin":
        try:
            info["cpu"] = subprocess.check_output(
                ["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip()
            mem = int(subprocess.check_output(["sysctl", "-n", "hw.memsize"], text=True))
            info["memory_gb"] = round(mem / 1024**3)
        except Exception:
            pass
    return info


def machine_state() -> dict[str, Any]:
    """Load and memory pressure when the run started (idle vs loaded machine)."""
    state: dict[str, Any] = {"load_avg_1m": round(os.getloadavg()[0], 2)}
    if sys.platform == "darwin":
        try:
            swap = subprocess.check_output(["sysctl", "-n", "vm.swapusage"], text=True)
            state["swap_used"] = swap.split("used =")[1].split()[0]
        except Exception:
            pass
    return state


def warm_up_llm(settings: Settings) -> None:
    """Load the local model once so the first scored turn does not pay for a cold start."""
    try:
        httpx.post(f"{settings.llm_base_url.rstrip('/')}/chat/completions", timeout=180,
                   headers={"Authorization": f"Bearer {settings.llm_api_key}"},
                   json={"model": settings.llm_model, "max_tokens": 4,
                         "messages": [{"role": "user", "content": "hi"}]})
    except Exception as e:
        print(f"warning: LLM warm-up failed: {e}", file=sys.stderr)


def judge_batch(settings: Settings, items: list[dict[str, str]], size: int = 4) -> dict[str, bool]:
    """Grade KB answers against hand-written reference facts, a few per LLM call."""
    out: dict[str, bool] = {}
    for i in range(0, len(items), size):
        out.update(_judge_chunk(settings, items[i:i + size]))
    return out


def _judge_chunk(settings: Settings, items: list[dict[str, str]]) -> dict[str, bool]:
    if not items:
        return {}
    lines = "\n\n".join(
        f"ID: {i['id']}\nQUESTION: {i['question']}\nREFERENCE: {i['reference']}\n"
        f"AGENT ANSWER: {i['answer'][:600]}" for i in items)
    prompt = (
        "You grade a support voice agent. For each item decide if the AGENT ANSWER is consistent "
        "with the REFERENCE and does not contradict it or invent facts. Spoken numbers count "
        "('two hundred fifty' equals 250). Reply with JSON only: "
        '{"results": [{"id": "...", "correct": true}]}.\n\n' + lines)
    try:
        r = httpx.post(
            f"{settings.llm_base_url.rstrip('/')}/chat/completions", timeout=300,
            headers={"Authorization": f"Bearer {settings.llm_api_key}"},
            json={"model": settings.llm_model, "temperature": 0, "max_tokens": 600, **settings.llm_extra,
                  "response_format": {"type": "json_object"},
                  "messages": [{"role": "user", "content": prompt}]})
        r.raise_for_status()
        data = json.loads(r.json()["choices"][0]["message"]["content"])
        return {str(x["id"]): bool(x["correct"]) for x in data["results"]}
    except Exception as e:
        print(f"warning: judge failed: {e}", file=sys.stderr)
        return {}


async def run_scenario(scn: Scenario, config: str, settings: Settings,
                       stt_recordings: dict[str, list[str]]) -> tuple[CallResult, list[np.ndarray]]:
    audio = caller_audio(scn, config)
    turns = [CallerTurn(a, barge_in=bool(t.get("barge_in")), barge_delay_s=1.2)
             for a, t in zip(audio, scn.turns, strict=True)]
    kb = injection_kb(settings) if scn.kb == "injection" else get_kb(settings)
    if config != "ci":
        return await run_call(turns, settings, kb=kb, call_id=scn.id), audio
    server = FakeLLMServer(scn.fake or [])
    base = await server.start()
    try:
        s = settings.model_copy(update={"llm_base_url": base})
        from voice_desk.services import make_llm

        res = await run_call(
            turns, s, kb=kb, call_id=scn.id, llm=make_llm(s),
            stt=RecordedSTT(stt_recordings.get(scn.id, [])), tts=SilentTTS(), reply_timeout=30)
    finally:
        await server.stop()
    return res, audio


GROQ_URL = "https://api.groq.com/openai/v1"
CLOUD_MODEL = os.environ.get("EVAL_CLOUD_MODEL", "openai/gpt-oss-20b")


def settings_for(config: str) -> Settings:
    if config == "cloud":
        # only the LLM is remote; STT and TTS stay local so both rows share one pipeline
        base = Settings()
        extra = {"reasoning_effort": "low"} if "gpt-oss" in CLOUD_MODEL else {}
        return base.model_copy(update={
            "llm_base_url": GROQ_URL, "llm_model": CLOUD_MODEL, "llm_api_key": base.groq_api_key,
            "llm_extra": extra, "llm_summary": False})
    if config == "ci":
        # recorded STT answers one transcript per detected segment, so keep the stop window wide
        # enough that the pauses in the recorded audio never split a turn; turn-taking quality is
        # measured by the full runs, not by this subset
        return Settings(llm_summary=False, kb_embeddings=False, llm_api_key="fake",
                        llm_model="fake", idle_timeout_secs=60, vad_stop_secs=0.5)
    return Settings(llm_summary=False)


async def main(args: argparse.Namespace) -> int:
    config = args.config
    settings = settings_for(config)
    if config == "cloud" and not settings.llm_api_key:
        print("cloud config needs GROQ_API_KEY (environment or .env)")
        return 2
    scenarios = [s for s in load_scenarios() if config != "ci" or s.ci]
    if args.only:
        wanted = set(args.only.split(","))
        scenarios = [s for s in scenarios if s.id in wanted]
    scenarios = pick(scenarios, args.subset)
    out_dir = RESULTS / (args.out or config)
    out_dir.mkdir(parents=True, exist_ok=True)
    per_path = out_dir / "per_scenario.jsonl"
    done: dict[str, dict[str, Any]] = {}
    if args.resume and per_path.exists():
        for line in per_path.read_text().splitlines():
            r = json.loads(line)
            done[r["id"]] = r
    elif per_path.exists():
        per_path.unlink()
    stt_recordings: dict[str, list[str]] = {}
    if config == "ci":
        stt_recordings = json.loads((RECORDED / "stt.json").read_text())
    if config == "local":
        warm_up_llm(settings)

    start_state = machine_state()
    results: list[dict[str, Any]] = list(done.values())
    recorded: dict[str, list[str]] = {}
    for i, scn in enumerate(scenarios, 1):
        if scn.id in done:
            continue
        free = shutil.disk_usage("/").free
        if free < MIN_FREE_BYTES:
            print(f"stopping: only {free / 1024**3:.1f} GB free (limit 4 GB)")
            break
        if config == "cloud" and args.pace_s and i > 1:
            await asyncio.sleep(args.pace_s)  # stay under the provider's tokens-per-minute cap
        print(f"[{i}/{len(scenarios)}] {scn.id} ...", flush=True)
        res, audio = await run_scenario(scn, config, settings, stt_recordings)
        sc = score_call(scn, res)
        sc["question"] = scn.turns[0]["say"]
        sc["judge_reference"] = scn.expect.get("judge")
        sc["has_facts"] = "say_any" in scn.expect
        results.append(sc)
        with per_path.open("a") as f:
            f.write(json.dumps(sc) + "\n")
        print(f"    rule_pass={sc['rule_pass']} failures={sc['failures']} "
              f"outcome={sc['outcome']} {res.duration_s}s", flush=True)
        if args.record and scn.ci and config == "local":
            recorded[scn.id] = sc["user_text"]
            (RECORDED / "audio").mkdir(parents=True, exist_ok=True)
            for j, a in enumerate(audio):
                sf.write(RECORDED / "audio" / f"{scn.id}-{j}.flac", a, 16000, format="FLAC")

    # answer-correctness judge (batched, local model) for scenarios that define a reference
    judged: dict[str, bool] = {}
    if config != "ci":
        items = [{"id": r["id"], "question": r["question"], "reference": r["judge_reference"],
                  "answer": r["bot_text"]} for r in results
                 if r.get("judge_reference") and not r["has_facts"]]
        judged = judge_batch(settings, items)
    for r in results:
        r["judge"] = judged.get(r["id"])
        r["passed"] = bool(r["rule_pass"]) and r["judge"] is not False

    if args.record and config == "local" and recorded:
        existing = json.loads((RECORDED / "stt.json").read_text()) if (
            RECORDED / "stt.json").exists() else {}
        existing.update(recorded)
        (RECORDED / "stt.json").write_text(json.dumps(existing, indent=1, sort_keys=True) + "\n")

    metrics = aggregate(results)
    metrics.update({
        "config": config,
        "judge": ({"model": settings.llm_model, "answered": len(judged),
                   "scope": "only scenarios whose correctness cannot be checked by rules (no expected facts)",
                   "note": "the same small local model grades its own answers; treat as a weak "
                           "signal. On answers with checkable facts it flipped between runs, so "
                           "those are scored by rules only."}
                  if config != "ci" else None),
        "stack": ({"llm": settings.llm_model, "stt": f"faster-whisper {settings.whisper_model} "
                   f"{settings.whisper_compute_type}", "tts": f"kokoro {settings.kokoro_voice}",
                   "vad_stop_secs": settings.vad_stop_secs, "smart_turn": settings.smart_turn,
                   "llm_host": "groq" if config == "cloud" else "ollama (local)"}
                  if config != "ci" else {"llm": "scripted fake", "stt": "recorded",
                                          "tts": "silent tone"}),
        "machine": machine_info(),
        "machine_state_at_start": start_state,
        "wall_clock_s": round(sum(r["duration_s"] for r in results)),
        "scenario_results": [
            {k: r[k] for k in ("id", "category", "passed", "rule_pass", "judge", "failures",
                               "outcome", "wer", "tools", "duration_s")} for r in results],
    })
    (out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    write_report(out_dir / "REPORT.md", metrics, results)
    ts = metrics["task_success"]
    print(f"task success {ts['passed']}/{ts['total']}  wer={metrics['wer']}  "
          f"v2v p50/p95={metrics['voice_to_voice_ms']['p50']}/{metrics['voice_to_voice_ms']['p95']}")
    if config == "ci" and ts["passed"] < ts["total"]:
        return 1  # the deterministic subset is a gate: every scenario must pass
    return 0


def cli() -> None:
    ap = argparse.ArgumentParser(prog="python -m evals.run")
    ap.add_argument("--config", choices=["local", "cloud", "ci"], default="local")
    ap.add_argument("--subset", type=int, default=None, help="run N scenarios spread over categories")
    ap.add_argument("--only", default=None, help="comma separated scenario ids")
    ap.add_argument("--pace-s", type=float, default=45.0,
                    help="cloud only: pause between scenarios to respect rate limits")
    ap.add_argument("--out", default=None, help="results sub-directory (default: the config name)")
    ap.add_argument("--resume", action="store_true", help="skip scenarios already in per_scenario.jsonl")
    ap.add_argument("--record", action="store_true",
                    help="local only: save caller audio and STT output for the CI scenarios")
    args = ap.parse_args()
    sys.exit(asyncio.run(main(args)))


if __name__ == "__main__":
    cli()
