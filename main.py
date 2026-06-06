#!/usr/bin/env python3
import argparse
from pathlib import Path

from processors import get_processor
from writers.markdown_writer import MarkdownWriter


def main():
    parser = argparse.ArgumentParser(
        description="Processa documentos e gera Markdown para RAG/Open-WebUI."
    )

    parser.add_argument("input", help="Arquivo de entrada")
    parser.add_argument("-o", "--output", default="saida_documentos")
    parser.add_argument("--max-chars", type=int, default=6000)
    parser.add_argument("--overlap", type=int, default=500)

    args = parser.parse_args()

    input_path = Path(args.input)
    output_dir = Path(args.output)

    if not input_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {input_path}")

    output_dir.mkdir(parents=True, exist_ok=True)

    processor_class = get_processor(input_path)

    processor = processor_class(
        input_path=input_path,
        output_dir=output_dir,
        max_chars=args.max_chars,
        overlap=args.overlap,
    )

    chunks = processor.process()

    writer = MarkdownWriter(output_dir)
    writer.write(chunks)

    print(f"\nFinalizado. Total de chunks: {len(chunks)}")


if __name__ == "__main__":
    main()