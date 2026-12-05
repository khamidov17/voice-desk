"""Records provider rate-limit (HTTP 429) responses so latency can be attributed to them."""

from __future__ import annotations

import time

HITS: list[float] = []  # time.perf_counter() of each 429 seen


def count_between(start: float, end: float) -> int:
    return sum(1 for h in HITS if start <= h <= end)


async def on_response(response: object) -> None:
    if getattr(response, "status_code", 0) == 429:
        HITS.append(time.perf_counter())
