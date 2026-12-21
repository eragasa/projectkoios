"""Capture bounded local evidence for the PDF-to-transcript runbook."""

from __future__ import annotations

import argparse
import json
import subprocess
from dataclasses import asdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from projectkoios.ingestion.models import SourceDocument
from projectkoios.ingestion.pdf.adapters.pymupdf.extraction import (
    PyMuPdfExtractor,
)

VERSION = "0.1.0"
DPI = 300


def main() -> None:
    """Extract native evidence and OCR only the selected scan pages."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--source-url", required=True)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--first-page", type=int, required=True)
    parser.add_argument("--last-page", type=int, required=True)
    args = parser.parse_args()

    payload = args.pdf.read_bytes()
    digest = sha256(payload).hexdigest()
    if digest != args.sha256:
        parser.error("PDF does not match its expected SHA-256")
    if not 1 <= args.first_page <= args.last_page <= args.first_page + 31:
        parser.error("Select between 1 and 32 positive viewer pages")
    source = SourceDocument.from_bytes(
        payload,
        source_id=f"source-document:sha256:{digest}",
        media_type="application/pdf",
        locator=args.source_url,
    )
    result = PyMuPdfExtractor().extract(source, BytesIO(payload))
    total_pages = len(result.document.pages)
    if args.last_page > total_pages:
        parser.error("Selection exceeds the PDF page count")
    pages = result.document.pages[args.first_page - 1 : args.last_page]
    if any(block.text for page in pages for block in page.blocks):
        parser.error("This scan-only pilot does not reconcile native text")

    output = args.output
    output.mkdir(mode=0o700)
    (output / "native-extraction.json").write_text(
        json.dumps(asdict(result), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    render = [
        "pdftoppm",
        "-f",
        str(args.first_page),
        "-l",
        str(args.last_page),
        "-r",
        str(DPI),
        "-gray",
        "-png",
        str(args.pdf),
        str(output / "viewer"),
    ]
    subprocess.run(render, check=True)
    ocr = ["tesseract", "stdin", "stdout", "-l", "eng", "--psm", "3"]
    for i in range(args.first_page, args.last_page + 1):
        stem = f"viewer-{i:0{len(str(total_pages))}d}"
        image = (output / f"{stem}.png").read_bytes()
        for kind, suffix in (([], "txt"), (["tsv"], "tsv")):
            run = subprocess.run(
                [*ocr, *kind], input=image, capture_output=True, check=True
            )
            if not run.stdout.strip():
                raise ValueError(f"Missing OCR {suffix} output for {stem}")
            (output / f"{stem}.ocr.{suffix}").write_bytes(run.stdout)
            (output / f"{stem}.{suffix}.log").write_bytes(run.stderr)

    poppler = subprocess.run(
        ["pdftoppm", "-v"], check=True, capture_output=True, text=True
    )
    tesseract = subprocess.run(
        ["tesseract", "--version"], check=True, capture_output=True, text=True
    )
    receipt = {
        "script_version": VERSION,
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "pdf_sha256": digest,
        "pdf_page_count": total_pages,
        "viewer_pages": list(range(args.first_page, args.last_page + 1)),
        "native_extractor": result.manifest.extractor_version,
        "native_characters": [
            sum(len(block.text or "") for block in page.blocks)
            for page in pages
        ],
        "render_options": render[1:-2],
        "render_version": poppler.stderr.splitlines()[0],
        "ocr_options": ocr[1:],
        "ocr_version": tesseract.stdout.splitlines()[0],
    }
    (output / "capture.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
