from abc import ABC, abstractmethod
from pathlib import Path

from core.chunk import DocumentChunk


class BaseProcessor(ABC):
    supported_extensions: list[str] = []

    def __init__(
        self,
        input_path: Path,
        output_dir: Path,
        max_chars: int,
        overlap: int,
    ):
        self.input_path = input_path
        self.output_dir = output_dir
        self.max_chars = max_chars
        self.overlap = overlap

    @abstractmethod
    def process(self) -> list[DocumentChunk]:
        pass