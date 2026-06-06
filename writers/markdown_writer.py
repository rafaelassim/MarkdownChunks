import json
from pathlib import Path

from core.chunk import DocumentChunk


class MarkdownWriter:
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.markdown_dir = output_dir / "markdown"
        self.markdown_dir.mkdir(parents=True, exist_ok=True)

    def write(self, chunks: list[DocumentChunk]):
        index_data = {
            "documents": [],
        }

        for global_index, chunk in enumerate(chunks, start=1):
            safe_source = Path(chunk.source_file).stem

            if chunk.page:
                filename = f"{safe_source}_p{chunk.page:04d}_chunk{chunk.chunk_index:02d}.md"
            else:
                filename = f"{safe_source}_chunk{chunk.chunk_index:04d}.md"

            md_path = self.markdown_dir / filename
            md_content = self.build_markdown(chunk, global_index)

            md_path.write_text(md_content, encoding="utf-8")

            index_data["documents"].append({
                "markdown_file": str(md_path),
                "source_file": chunk.source_file,
                "page": chunk.page,
                "chunk_index": chunk.chunk_index,
                "images": chunk.images,
                "metadata": chunk.metadata,
            })

        index_path = self.output_dir / "index.json"
        index_path.write_text(
            json.dumps(index_data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        print(f"\nMarkdown salvo em: {self.markdown_dir}")
        print(f"Índice salvo em: {index_path}")

    def build_markdown(self, chunk: DocumentChunk, global_index: int) -> str:
        page_value = chunk.page if chunk.page is not None else ""

        md = f"""---
source: "{chunk.source_file}"
page: "{page_value}"
chunk: {chunk.chunk_index}
chunk_global: {global_index}
type: "{chunk.metadata.get("type", "unknown")}"
---

# {chunk.title}

{chunk.text}
"""

        if chunk.images:
            md += "\n\n## Imagens relacionadas\n\n"

            for img in chunk.images:
                md += f"![Imagem {img['index']} da página {img['page']}]({img['relative_path']})\n\n"

        return md