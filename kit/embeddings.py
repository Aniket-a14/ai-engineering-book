"""embeddings.py: turn text into vectors, with a real and an offline implementation.

* OllamaEmbedder   real embeddings from a local model (default nomic-embed-text).
* HashingEmbedder  deterministic bag-of-words hashing; no model, no network.
                   Good enough to test retrieval plumbing; NOT a semantic model.
"""
from __future__ import annotations

import hashlib
import math
import re
from typing import Protocol

import httpx


class Embedder(Protocol):
    name: str
    dim: int

    def embed(self, texts: list[str]) -> list[list[float]]: ...


def normalise(v: list[float]) -> list[float]:
    n = math.sqrt(sum(x * x for x in v))
    return [x / n for x in v] if n else v


class OllamaEmbedder:
    def __init__(self, model: str = "nomic-embed-text", base_url: str = "http://localhost:11434",
                 timeout: float = 120.0):
        self.name = f"ollama:{model}"
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.dim = 0  # learned from the first response

    def embed(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        r = httpx.post(f"{self.base_url}/api/embed", json={"model": self.model, "input": texts},
                       timeout=self.timeout)
        r.raise_for_status()
        vecs = [normalise(v) for v in r.json()["embeddings"]]
        self.dim = len(vecs[0])
        return vecs


_TOKEN = re.compile(r"[a-z0-9]+")


class HashingEmbedder:
    """Feature hashing of word unigrams and bigrams into `dim` buckets, L2-normalised."""

    def __init__(self, dim: int = 512):
        self.name = f"hashing:{dim}"
        self.dim = dim

    def _bucket(self, token: str) -> tuple[int, float]:
        h = int.from_bytes(hashlib.blake2b(token.encode(), digest_size=8).digest(), "big")
        return h % self.dim, 1.0 if (h >> 63) & 1 else -1.0

    def embed(self, texts: list[str]) -> list[list[float]]:
        out = []
        for t in texts:
            words = _TOKEN.findall(t.lower())
            feats = words + [f"{a}_{b}" for a, b in zip(words, words[1:])]
            v = [0.0] * self.dim
            for f in feats:
                i, sign = self._bucket(f)
                v[i] += sign
            out.append(normalise(v))
        return out


def cosine(a: list[float], b: list[float]) -> float:
    """Cosine similarity; equals the dot product when both vectors are normalised."""
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b)) / (na * nb) if na and nb else 0.0
