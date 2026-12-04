from pathlib import Path

import pytest

from voice_desk.config import Settings
from voice_desk.kb import KBIndex
from voice_desk.session import CallSession
from voice_desk.store import Store

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def kb() -> KBIndex:
    return KBIndex(ROOT / "data" / "kb", use_embeddings=False)


@pytest.fixture
def session(kb: KBIndex) -> CallSession:
    return CallSession("t1", Settings(llm_summary=False), Store(":memory:"), kb)
