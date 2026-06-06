from pathlib import Path

from processors.pdf_processor import PDFProcessor
from processors.txt_processor import TXTProcessor


PROCESSORS = [
    PDFProcessor,
    TXTProcessor,
]


def get_processor(input_path: Path):
    extension = input_path.suffix.lower()

    for processor_class in PROCESSORS:
        if extension in processor_class.supported_extensions:
            return processor_class

    raise ValueError(f"Formato não suportado ainda: {extension}")