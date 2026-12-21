import pytest

import rag

# Similarity is computed as 1 - (L2 distance / 2); the default threshold is 0.60,
# so a distance of 0.4 (similarity 0.8) is relevant and 1.2 (0.4) is not.
RELEVANT = 0.4
IRRELEVANT = 1.2

FALLBACK = "That detail isn't in my current knowledge base — Tania can answer directly."


def test_retrieve_keeps_only_chunks_above_the_similarity_threshold(use_collection):
    collection = use_collection(
        [
            ("Built ForgeStack, a secure CI/CD demo.", "cv.md", RELEVANT),
            ("Grew up near the sea.", "memoir.md", IRRELEVANT),
        ]
    )

    chunks = rag._retrieve("What has Tania built?", collection)

    assert [c["source"] for c in chunks] == ["cv.md"]
    assert chunks[0]["similarity"] == pytest.approx(0.8)


def test_out_of_scope_question_sends_no_excerpts_and_returns_no_sources(
    use_collection, fake_claude
):
    use_collection(
        [
            ("Built ForgeStack, a secure CI/CD demo.", "cv.md", IRRELEVANT),
            ("Mentors 50+ learners at 01Founders.", "cv.md", IRRELEVANT),
        ]
    )
    fake_claude.reply = FALLBACK

    result = rag.query("What is Tania's favourite pizza topping?")

    sent = fake_claude.calls[0]
    assert sent["messages"] == [
        {
            "role": "user",
            "content": "Question: What is Tania's favourite pizza topping?\n\n"
            "No relevant excerpts found.",
        }
    ]
    assert result.answer == FALLBACK
    assert result.sources == []


def test_system_prompt_tells_claude_to_refuse_rather_than_invent():
    assert FALLBACK in rag.SYSTEM_PROMPT
    assert "Only use information present in the provided excerpts" in rag.SYSTEM_PROMPT
    assert "Never invent skills, projects, or experiences" in rag.SYSTEM_PROMPT


def test_in_scope_question_sends_excerpts_with_sources_and_dedupes_them(
    use_collection, fake_claude
):
    use_collection(
        [
            ("Built ForgeStack, a secure CI/CD demo.", "cv.md", RELEVANT),
            ("Leads with Semgrep, CodeQL and Trivy.", "cv.md", RELEVANT),
            ("Ran operations at Wimbledon.", "memoir.md", RELEVANT),
        ]
    )

    result = rag.query("What has Tania built?")

    prompt = fake_claude.calls[0]["messages"][0]["content"]
    assert "[source: cv.md]\nBuilt ForgeStack, a secure CI/CD demo." in prompt
    assert "[source: memoir.md]\nRan operations at Wimbledon." in prompt
    assert prompt.endswith("Question: What has Tania built?")
    assert fake_claude.calls[0]["system"] == rag.SYSTEM_PROMPT
    assert result.sources == ["cv.md", "memoir.md"]


def test_blank_question_is_answered_without_calling_claude(use_collection, fake_claude):
    collection = use_collection([])

    result = rag.query("   ")

    assert result.answer == "Please ask a question about Tania."
    assert fake_claude.calls == []
    assert collection.queries == []
