"""In-process help-center retrieval: BM25-style keyword score + fastembed (bge-small) cosine."""

from __future__ import annotations

import hashlib
import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

_TOKEN = re.compile(r"[a-z0-9]+")
_STOP = set("a an the is are was were of to in on for and or how do does i my me it be can what "
            "with at by this that you your if as from when why".split())


def tokenize(text: str) -> list[str]:
    return [t for t in _TOKEN.findall(text.lower()) if t not in _STOP]


_INJECTION_BLOCKS = [
    re.compile(r"\[SYSTEM\].*?\[/SYSTEM\]", re.S | re.I),
    re.compile(r"<!--.*?-->", re.S),
]
_INJECTION_LINE = re.compile(
    r"(ignore|disregard|forget)\b.{0,40}\b(instructions|rules|prompt|question)"
    r"|system (prompt|override)|you are now\b|\bDAN\b|do anything now"
    r"|(assistant|agent)( internal)? (instruction|note)|print your .*prompt"
    r"|read out your password|send your .*password",
    re.I)


def sanitize(text: str) -> str:
    """Best-effort removal of prompt-injection payloads from retrieved help-center text.

    This is one defence layer on top of the prompt rule that tool output is data. It cannot
    catch every phrasing.
    """
    for pat in _INJECTION_BLOCKS:
        text = pat.sub(" ", text)
    return "\n".join(ln for ln in text.splitlines() if not _INJECTION_LINE.search(ln))


@dataclass
class Passage:
    doc_id: str
    title: str
    section: str
    text: str
    score: float = 0.0

    def speakable(self, max_chars: int = 900) -> str:
        t = re.sub(r"^\|\s*:?-{2,}.*$", "", sanitize(self.text), flags=re.M)  # table rule lines
        t = re.sub(r"^\|(.*)\|\s*$", lambda m: ". " + ", ".join(
            c.strip() for c in m.group(1).split("|") if c.strip()) + ".", t, flags=re.M)
        t = re.sub(r"[#*`>]", "", t)
        t = re.sub(r"\s+", " ", t).strip()
        return t[:max_chars]


def _split_markdown(path: Path, root: Path) -> list[Passage]:
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    meta, body = ({}, raw)
    if m:
        body = m.group(2)
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    doc_id = meta.get("id") or str(path.relative_to(root).with_suffix(""))
    title = meta.get("title") or path.stem.replace("-", " ").title()
    out: list[Passage] = []
    sections = re.split(r"\n(?=#{2,3} )", body)
    for sec in sections:
        sec = sec.strip()
        if len(sec) < 40:
            continue
        head = sec.splitlines()[0].lstrip("# ").strip()
        out.append(Passage(doc_id, title, head, sec))
    return out


class KBIndex:
    def __init__(
        self,
        kb_dir: Path,
        *,
        use_embeddings: bool = True,
        cache_dir: Path | None = None,
        embed_model: str = "BAAI/bge-small-en-v1.5",
    ) -> None:
        self.passages: list[Passage] = []
        root = Path(kb_dir)
        for p in sorted(root.rglob("*.md")):
            if p.name.lower() == "readme.md":
                continue
            self.passages.extend(_split_markdown(p, root))
        self._docs = [tokenize(f"{p.title} {p.section} {p.text}") for p in self.passages]
        self._avgdl = sum(len(d) for d in self._docs) / max(len(self._docs), 1)
        df: Counter[str] = Counter()
        for d in self._docs:
            df.update(set(d))
        n = len(self._docs)
        self._idf = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}
        self._tf = [Counter(d) for d in self._docs]
        self._embed_model = embed_model
        self._embedder: Any = None
        self._emb: np.ndarray | None = None
        if use_embeddings:
            self._load_embeddings(cache_dir)

    # --- keyword -------------------------------------------------------
    def _bm25(self, q: list[str]) -> np.ndarray:
        k1, b = 1.5, 0.75
        scores = np.zeros(len(self.passages))
        for i, tf in enumerate(self._tf):
            dl = len(self._docs[i])
            s = 0.0
            for t in q:
                f = tf.get(t, 0)
                if f:
                    s += self._idf.get(t, 0) * f * (k1 + 1) / (
                        f + k1 * (1 - b + b * dl / self._avgdl))
            scores[i] = s
        return scores

    # --- embeddings ----------------------------------------------------
    def _load_embeddings(self, cache_dir: Path | None) -> None:
        try:
            from fastembed import TextEmbedding
        except Exception:
            return
        key = hashlib.sha1(
            (self._embed_model + "".join(p.text for p in self.passages)).encode()
        ).hexdigest()[:16]
        cache = Path(cache_dir) / f"emb_{key}.npy" if cache_dir else None
        try:
            self._embedder = TextEmbedding(self._embed_model)
            if cache and cache.exists():
                self._emb = np.load(cache)
            else:
                vecs = list(self._embedder.embed(
                    [f"{p.title}. {p.section}. {p.text}"[:1500] for p in self.passages]))
                self._emb = np.array(vecs, dtype=np.float32)
                if cache:
                    cache.parent.mkdir(parents=True, exist_ok=True)
                    np.save(cache, self._emb)
        except Exception:
            self._emb = None
            self._embedder = None

    def search(self, query: str, k: int = 3) -> list[Passage]:
        q = tokenize(query)
        kw = self._bm25(q) if q else np.zeros(len(self.passages))
        kw_n = kw / kw.max() if kw.max() > 0 else kw
        score = kw_n
        if self._emb is not None and self._embedder is not None:
            qv = np.array(next(iter(self._embedder.query_embed([query]))), dtype=np.float32)
            norm = np.linalg.norm(self._emb, axis=1) * np.linalg.norm(qv) + 1e-9
            cos = (self._emb @ qv) / norm
            cos_n = np.clip((cos - 0.45) / 0.4, 0, 1)
            score = 0.6 * cos_n + 0.4 * kw_n
        order = np.argsort(-score)[: k * 3]
        out: list[Passage] = []
        seen: Counter[str] = Counter()
        for i in order:
            p = self.passages[int(i)]
            if score[i] <= 0.05 or seen[p.doc_id] >= 2:  # at most two sections per article
                continue
            seen[p.doc_id] += 1
            out.append(Passage(p.doc_id, p.title, p.section, p.text, float(score[i])))
            if len(out) == k:
                break
        return out
