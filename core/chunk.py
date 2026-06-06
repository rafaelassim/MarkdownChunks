from dataclasses import dataclass, field


@dataclass
class DocumentChunk:
    source_file: str
    title: str
    text: str
    page: int | None = None
    chunk_index: int = 1
    images: list[dict] = field(default_factory=list)
    metadata: dict = field(default_factory=dict)