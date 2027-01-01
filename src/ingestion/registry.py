from uuid import uuid4

from src.ingestion.docs import Document
from src.ingestion.content import Content
from src.ingestion.occurrence import Occurrence
from src.ingestion.normalization import normalize_text
from src.ingestion.hashing import generate_content_hash


class IngestionRegistry:

    def __init__(self):
        self.documents: dict[str, Document] = {}
        self.contents_by_hash: dict[str, Content] = {}
        self.occurrences: dict[str, Occurrence] = {}

    def add_document(self, document: Document):
        if document.document_id in self.documents:
            raise ValueError("Document already exists")

        self.documents[document.document_id] = document

    def add_occurrence(
        self,
        document_id: str,
        text: str,
        page_start: int | None = None,
        page_end: int | None = None,
        section_path: tuple[str, ...] = ()
    ) -> Occurrence:

        if document_id not in self.documents:
            raise ValueError("Document does not exist")

        normalized_text = normalize_text(text)
        content_hash = generate_content_hash(normalized_text)

        content = self.contents_by_hash.get(content_hash)

        if content is None:
            content = Content(
                content_id=str(uuid4()),
                text=normalized_text,
                content_hash=content_hash
            )

            self.contents_by_hash[content_hash] = content

        occurrence = Occurrence(
            occurrence_id=str(uuid4()),
            document_id=document_id,
            content_id=content.content_id,
            page_start=page_start,
            page_end=page_end,
            section_path=section_path
        )

        self.occurrences[occurrence.occurrence_id] = occurrence

        return occurrence