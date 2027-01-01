from pathlib import Path

from src.ingestion.docs import Document
from src.ingestion.registry import IngestionRegistry


def create_document(document_id, filename):
    return Document(
        document_id=document_id,
        file_name=filename,
        file_hash=f"hash_{document_id}",
        domain="AI/ML",
        source_path=Path(f"data/raw/{filename}")
    )


def test_registry_adds_document():
    registry = IngestionRegistry()

    document = create_document(
        "doc_1",
        "neural_networks.pdf"
    )

    registry.add_document(document)

    assert "doc_1" in registry.documents
    assert registry.documents["doc_1"] == document


def test_duplicate_content_is_reused():
    registry = IngestionRegistry()

    document = create_document("doc_1", "neural_networks.pdf")
    registry.add_document(document)

    first = registry.add_occurrence(
        document_id="doc_1",
        text="Neural networks learn patterns.",
        page_start=12,
        page_end=12,
        section_path=("Introduction",)
    )

    second = registry.add_occurrence(
        document_id="doc_1",
        text="Neural   networks learn patterns.",
        page_start=35,
        page_end=35,
        section_path=("Conclusion",)
    )

    assert first.content_id == second.content_id
    assert first.occurrence_id != second.occurrence_id

    assert len(registry.contents_by_hash) == 1
    assert len(registry.occurrences) == 2


def test_same_content_across_documents_is_reused():
    registry = IngestionRegistry()

    doc_a = create_document("doc_1", "neural_networks.pdf")
    doc_b = create_document("doc_2", "deep_learning.pdf")

    registry.add_document(doc_a)
    registry.add_document(doc_b)

    first = registry.add_occurrence(
        "doc_1",
        "Neural networks learn patterns.",
        page_start=12
    )

    second = registry.add_occurrence(
        "doc_2",
        "Neural networks learn patterns.",
        page_start=47
    )

    assert first.content_id == second.content_id
    assert first.document_id != second.document_id

    assert len(registry.contents_by_hash) == 1
    assert len(registry.occurrences) == 2


def test_cannot_add_duplicate_document_id():
    registry = IngestionRegistry()

    document = create_document("doc_1", "neural_networks.pdf")

    registry.add_document(document)

    duplicate = create_document("doc_1", "another_file.pdf")

    try:
        registry.add_document(duplicate)
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_cannot_add_occurrence_for_unknown_document():
    registry = IngestionRegistry()

    try:
        registry.add_occurrence(
            document_id="unknown_doc",
            text="Neural networks learn patterns."
        )
        assert False, "Expected ValueError"
    except ValueError:
        pass