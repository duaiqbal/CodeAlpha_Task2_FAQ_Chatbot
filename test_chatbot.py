"""
test_chatbot.py

Basic tests for the FAQ chatbot.

Run with:
    python -m pytest tests/
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pytest  # noqa: E402

from src.chatbot import FAQChatbot, FAQNotFoundError, EmptyFAQDataError  # noqa: E402
from src.preprocessing import clean_text  # noqa: E402

FAQ_PATH = PROJECT_ROOT / "data" / "faqs.json"


@pytest.fixture(scope="module")
def bot():
    return FAQChatbot(FAQ_PATH)


# ----------------------------------------------------------------------
# Preprocessing tests
# ----------------------------------------------------------------------

def test_clean_text_lowercases_and_strips_punctuation():
    result = clean_text("What IS Artificial Intelligence?!")
    assert result == result.lower()
    assert "?" not in result
    assert "!" not in result


def test_clean_text_removes_stopwords_but_keeps_content_words():
    result = clean_text("What is the meaning of machine learning?")
    assert "machine" in result
    assert "learning" in result
    # common stopwords should be gone
    assert "the" not in result.split()
    assert "is" not in result.split()


def test_clean_text_handles_empty_string():
    assert clean_text("") == ""
    assert clean_text("   ") == ""


# ----------------------------------------------------------------------
# FAQ loading tests
# ----------------------------------------------------------------------

def test_faq_file_loads_successfully(bot):
    assert len(bot.questions) >= 15
    assert len(bot.questions) == len(bot.answers)


def test_missing_faq_file_raises_error(tmp_path):
    missing_path = tmp_path / "does_not_exist.json"
    with pytest.raises(FAQNotFoundError):
        FAQChatbot(missing_path)


def test_empty_faq_file_raises_error(tmp_path):
    empty_path = tmp_path / "empty.json"
    empty_path.write_text("[]", encoding="utf-8")
    with pytest.raises(EmptyFAQDataError):
        FAQChatbot(empty_path)


# ----------------------------------------------------------------------
# Matching tests
# ----------------------------------------------------------------------

def test_matches_known_question_with_high_confidence(bot):
    result = bot.get_response("What is artificial intelligence?")
    assert result.is_confident is True
    assert "Artificial Intelligence" in result.answer or "AI" in result.answer


def test_matches_reworded_question(bot):
    result = bot.get_response("Explain machine learning to me")
    assert result.is_confident is True
    assert "learn" in result.answer.lower()


def test_low_similarity_triggers_fallback(bot):
    result = bot.get_response("What is the best pizza topping?")
    assert result.is_confident is False


def test_empty_input_is_handled_gracefully(bot):
    result = bot.get_response("")
    assert result.is_confident is False
    assert result.answer  # should not crash, should return some text


def test_whitespace_only_input_is_handled_gracefully(bot):
    result = bot.get_response("     ")
    assert result.is_confident is False
