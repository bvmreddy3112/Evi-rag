
import hashlib

from src.ingestion.normalization import normalize_text


def generate_content_hash(text: str) -> str:
    normalized = normalize_text(text)

    return hashlib.sha256(
        normalized.encode("utf-8")
    ).hexdigest()
