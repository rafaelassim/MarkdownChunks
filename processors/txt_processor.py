from core.chunk import DocumentChunk
from core.utils import clean_text, split_text
from processors.base import BaseProcessor


class TXTProcessor(BaseProcessor):
    supported_extensions = [".txt"]

    def process(self) -> list[DocumentChunk]:
        print(f"Processando TXT: {self.input_path.name}")

        text = self.input_path.read_text(encoding="utf-8", errors="ignore")
        text = clean_text(text)

        text_chunks = split_text(
            text,
            max_chars=self.max_chars,
            overlap=self.overlap,
        )

        chunks = []

        for index, chunk_text in enumerate(text_chunks, start=1):
            chunks.append(DocumentChunk(
                source_file=self.input_path.name,
                title=self.input_path.stem,
                text=chunk_text,
                chunk_index=index,
                metadata={
                    "type": "txt",
                },
            ))

        return chunks