
from src.ingestion.normalization import normalize_text
from src.ingestion.hashing import generate_content_hash


def test_multiple_spaces_produce_same_hash():
    a = "Neural   networks learn patterns."
    b = "Neural networks learn patterns."

    assert generate_content_hash(a) == generate_content_hash(b)


def test_different_content_produces_different_hash():
    a = "Neural networks learn patterns."
    b = "Neural networks learn representations."

    assert generate_content_hash(a) != generate_content_hash(b)


def test_line_endings_are_normalized():
    a = "Hello\r\nWorld"
    b = "Hello\nWorld"

    assert generate_content_hash(a) == generate_content_hash(b)


def test_normalization_is_idempotent():
    text = "  Neural   networks  \n\n\nLearn patterns.  "

    assert normalize_text(normalize_text(text)) == normalize_text(text)


def test_meaningful_spaces_are_preserved():
    assert normalize_text("machine learning") != normalize_text("machinelearning")
