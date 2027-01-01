from dataclasses import dataclass

@dataclass
class Occurrence:
    occurrence_id: str
    document_id: str
    content_id: str
    page_start: int | None = None
    page_end: int | None = None
    section_path: tuple[str, ...] = ()

    def __post_init__(self):
        if self.page_start is not None and self.page_start < 1:
            raise ValueError("page_start must be at least 1")

        if self.page_end is not None and self.page_end < 1:
            raise ValueError("page_end must be at least 1")

        if (
            self.page_start is not None
            and self.page_end is not None
            and self.page_end < self.page_start
        ):
            raise ValueError("page_end cannot be before page_start")