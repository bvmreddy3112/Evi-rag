from src.ingestion.occurrence import Occurrence

import pytest


def test_two_occurrences_can_reference_same_content():
    first = Occurrence(
        occurrence_id="occ_1",
        document_id="doc_1",
        content_id="content_1",
        page_start=10,
        page_end=10,
        section_path=("Introduction",)
    )

    second = Occurrence(
        occurrence_id="occ_2",
        document_id="doc_1",
        content_id="content_1",
        page_start=35,
        page_end=35,
        section_path=("Conclusion",)
    )

    assert first.content_id == second.content_id
    assert first.occurrence_id != second.occurrence_id


def test_occurrences_preserve_independent_locations():
    first = Occurrence(
        "occ_1", "doc_1", "content_1",
        10, 10, ("Introduction",)
    )

    second = Occurrence(
        "occ_2", "doc_1", "content_1",
        35, 35, ("Conclusion",)
    )

    assert first.page_start == 10
    assert second.page_start == 35
    assert first.section_path != second.section_path


def test_page_information_can_be_missing():
    occurrence = Occurrence(
        "occ_1", "doc_1", "content_1"
    )

    assert occurrence.page_start is None
    assert occurrence.page_end is None


def test_section_hierarchy_is_preserved():
    path = ("Machine Learning", "Neural Networks", "Backpropagation")

    occurrence = Occurrence(
        "occ_1",
        "doc_1",
        "content_1",
        section_path=path
    )

    assert occurrence.section_path == path
    assert len(occurrence.section_path) == 3




def test_end_page_cannot_be_before_start_page():
    with pytest.raises(ValueError):
        Occurrence(
            "occ_1",
            "doc_1",
            "content_1",
            page_start=20,
            page_end=15
        )


def test_page_number_must_be_positive():
    with pytest.raises(ValueError):
        Occurrence(
            "occ_1",
            "doc_1",
            "content_1",
            page_start=0
        )