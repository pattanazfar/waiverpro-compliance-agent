from __future__ import annotations

import argparse
from pathlib import Path

from .io_utils import ensure_dirs, write_json


def extract_guideline_text(pdf_path: Path) -> list[dict[str, str | int]]:
    if not pdf_path.exists():
        raise FileNotFoundError(f"Guidelines PDF not found: {pdf_path}")

    try:
        import pdfplumber
    except ImportError:
        pdfplumber = None

    pages: list[dict[str, str | int]] = []
    if pdfplumber is not None:
        with pdfplumber.open(str(pdf_path)) as pdf:
            for index, page in enumerate(pdf.pages, start=1):
                pages.append({"page": index, "text": page.extract_text(x_tolerance=1, y_tolerance=3) or ""})
        return pages

    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError("Install pdfplumber or pypdf to parse the guidelines PDF.") from exc

    reader = PdfReader(str(pdf_path))
    for index, page in enumerate(reader.pages, start=1):
        pages.append({"page": index, "text": page.extract_text() or ""})
    return pages


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Extract text from the WaiverPro guidelines PDF.")
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--out", type=Path, default=Path("outputs/data/guidelines_text.json"))
    args = parser.parse_args(argv)
    ensure_dirs(args.out.parent)
    write_json(args.out, extract_guideline_text(args.pdf))
    print(f"Wrote extracted guideline text to {args.out}")


if __name__ == "__main__":
    main()
