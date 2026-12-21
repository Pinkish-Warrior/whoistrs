import os

# config.py reads ANTHROPIC_API_KEY at import time. Tests never call the real
# API (see fake_claude below), so a placeholder is enough.
os.environ.setdefault("ANTHROPIC_API_KEY", "test-key-not-used")

from dataclasses import dataclass, field  # noqa: E402

import pytest  # noqa: E402

import rag  # noqa: E402


class FakeCollection:
    """Stands in for a Chroma collection: returns canned chunks and distances."""

    def __init__(self, chunks: list[tuple[str, str, float]]):
        # Each chunk: (text, source filename, L2 distance)
        self.chunks = chunks
        self.queries: list[dict] = []

    def query(self, query_texts, n_results, include):
        self.queries.append({"query_texts": query_texts, "n_results": n_results})
        return {
            "documents": [[text for text, _, _ in self.chunks]],
            "metadatas": [[{"source": source} for _, source, _ in self.chunks]],
            "distances": [[distance for _, _, distance in self.chunks]],
        }


@dataclass
class FakeClaude:
    """Records what would have been sent to the Claude API and returns a canned reply."""

    reply: str = "Tania built ForgeStack [source: cv.md]."
    calls: list[dict] = field(default_factory=list)

    def __call__(self, api_key):  # stands in for anthropic.Anthropic(api_key=...)
        self.api_key = api_key
        return self

    @property
    def messages(self):
        return self

    def create(self, **kwargs):
        self.calls.append(kwargs)

        @dataclass
        class Block:
            text: str

        @dataclass
        class Message:
            content: list

        return Message(content=[Block(text=self.reply)])


@pytest.fixture
def fake_claude(monkeypatch) -> FakeClaude:
    claude = FakeClaude()
    monkeypatch.setattr(rag.anthropic, "Anthropic", claude)
    return claude


@pytest.fixture
def use_collection(monkeypatch):
    def _use(chunks: list[tuple[str, str, float]]) -> FakeCollection:
        collection = FakeCollection(chunks)
        monkeypatch.setattr(rag, "_get_collection", lambda: collection)
        return collection

    return _use
