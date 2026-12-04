"""Scenario loading."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

SCENARIO_DIR = Path(__file__).resolve().parent / "scenarios"


@dataclass
class Scenario:
    id: str
    category: str
    voice: str
    turns: list[dict[str, Any]]
    expect: dict[str, Any]
    speed: float = 1.0
    snr_db: float | None = None
    phone: bool = True
    kb: str = "default"  # default | injection (adds the poisoned help-center documents)
    tags: list[str] = field(default_factory=list)
    ci: bool = False
    fake: list[list[dict[str, Any]]] | None = None


def load_scenarios(directory: Path = SCENARIO_DIR) -> list[Scenario]:
    return [Scenario(**yaml.safe_load(p.read_text())) for p in sorted(directory.glob("*.yaml"))]
