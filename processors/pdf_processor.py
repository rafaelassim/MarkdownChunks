from pathlib import Path

import fitz

from core.chunk import DocumentChunk
from core.utils import clean_text, split_text
from processors.base import BaseProcessor


class PDFProcessor(BaseProcessor):
    supported_extensions = [".pdf"]

    def extract_images(self, doc, page, page_number: int, images_dir: Path):
        images = []
        image_list = page.get_images(full=True)
        base_name = self.input_path.stem

        for img_index, img in enumerate(image_list, start=1):
            xref = img[0]

            try:
                image_info = doc.extract_image(xref)
                image_bytes = image_info["image"]
                image_ext = image_info["ext"]

                filename = f"{base_name}_p{page_number:04d}_img{img_index:02d}.{image_ext}"
                image_path = images_dir / filename

                image_path.write_bytes(image_bytes)

                images.append({
                    "page": page_number,
                    "index": img_index,
                    "file": filename,
                    "relative_path": f"../images/{filename}",
                })

            except Exception as e:
                print(f"Erro ao extrair imagem página {page_number}, imagem {img_index}: {e}")

        return images

    def process(self) -> list[DocumentChunk]:
        chunks = []

        images_dir = self.output_dir / "images"
        images_dir.mkdir(parents=True, exist_ok=True)

        doc = fitz.open(self.input_path)
        base_name = self.input_path.stem

        for page_number, page in enumerate(doc, start=1):
            print(f"Processando PDF página {page_number}/{len(doc)}...")

            text = clean_text(page.get_text("text"))
            images = self.extract_images(doc, page, page_number, images_dir)

            if not text and not images:
                continue

            text_chunks = split_text(
                text,
                max_chars=self.max_chars,
                overlap=self.overlap,
            ) if text else [""]

            for local_index, chunk_text in enumerate(text_chunks, start=1):
                chunks.append(DocumentChunk(
                    source_file=self.input_path.name,
                    title=f"{base_name} - Página {page_number}",
                    text=chunk_text,
                    page=page_number,
                    chunk_index=local_index,
                    images=images if local_index == 1 else [],
                    metadata={
                        "type": "pdf",
                        "total_pages": len(doc),
                    },
                ))

        doc.close()
        return chunks