import pytest
from fastapi.testclient import TestClient

import main
from rag import RAGResponse

client = TestClient(main.app)


def test_health():
    res = client.get("/health")

    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


@pytest.mark.parametrize(
    "question",
    ["", "   ", "x" * 501],
    ids=["empty", "whitespace", "over-500-chars"],
)
def test_invalid_questions_are_rejected_before_any_retrieval(monkeypatch, question):
    called = []
    monkeypatch.setattr(main, "query", lambda q: called.append(q))

    res = client.post("/query", json={"question": question})

    assert res.status_code == 422
    assert called == []


def test_question_is_trimmed_and_answer_returned(monkeypatch):
    seen = []

    def fake_query(question):
        seen.append(question)
        return RAGResponse(answer="Tania built ForgeStack.", sources=["cv.md"])

    monkeypatch.setattr(main, "query", fake_query)

    res = client.post("/query", json={"question": "  What has Tania built?  "})

    assert res.status_code == 200
    assert res.json() == {"answer": "Tania built ForgeStack.", "sources": ["cv.md"]}
    assert seen == ["What has Tania built?"]


def test_500_character_question_is_accepted(monkeypatch):
    monkeypatch.setattr(main, "query", lambda q: RAGResponse(answer="ok", sources=[]))

    res = client.post("/query", json={"question": "x" * 500})

    assert res.status_code == 200


def test_failure_returns_a_generic_500_without_leaking_details(monkeypatch):
    def broken_query(question):
        raise RuntimeError("anthropic.AuthenticationError: invalid x-api-key sk-ant-123")

    monkeypatch.setattr(main, "query", broken_query)

    res = client.post("/query", json={"question": "What has Tania built?"})

    assert res.status_code == 500
    assert res.json() == {"detail": "Query failed. Please try again."}
    assert "sk-ant" not in res.text


def test_out_of_scope_question_end_to_end(use_collection, fake_claude):
    use_collection([("Built ForgeStack.", "cv.md", 1.2)])
    fake_claude.reply = (
        "That detail isn't in my current knowledge base — Tania can answer directly."
    )

    res = client.post("/query", json={"question": "What is Tania's favourite pizza?"})

    assert res.status_code == 200
    assert res.json() == {
        "answer": "That detail isn't in my current knowledge base — Tania can answer directly.",
        "sources": [],
    }
