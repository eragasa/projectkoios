"""Compose a typed excerpt from a reviewed scan and retained page evidence."""

from __future__ import annotations

import argparse
import json
import re
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft202012Validator
from projectkoios.docs.renderers.markdown import MarkdownDocumentRenderer
from projectkoios.docs.semantic.blocks.display_math import DisplayMath
from projectkoios.docs.semantic.blocks.paragraph import Paragraph
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.inline_math import InlineMath
from projectkoios.docs.semantic.math_notation import MathNotation
from projectkoios.docs.semantic.source_reference import SourceReference
from projectkoios.docs.semantic.text import Text
from projectkoios.docs.semantic.transcript import SemanticTranscript

VERSION = "0.1.0"
MATH_PROFILE = "projectkoios-math-latex-v1"


def paragraph(text: str, evidence: SourceReference) -> Paragraph:
    """Lift reviewed inline LaTeX without inferring any missing notation."""
    parts: list[Text | InlineMath] = []
    for index, part in enumerate(re.split(r"\$([^$\n]+)\$", text)):
        if index % 2:
            parts.append(
                InlineMath(
                    expression=part,
                    notation=MathNotation.LATEX,
                    math_profile_id=MATH_PROFILE,
                    source_references=(evidence,),
                )
            )
        elif part:
            parts.append(Text(value=part))
    return Paragraph(content=tuple(parts), source_references=(evidence,))


def write_json(path: Path, payload: bytes) -> None:
    """Write a new JSON artifact without replacing retained bytes."""
    with path.open("xb") as destination:
        destination.write(payload)


def main() -> None:
    """Use the review record and one exact Ingestion image span per page."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selection", type=Path)
    parser.add_argument("--schema", type=Path, required=True)
    args = parser.parse_args()
    destination = args.selection
    raw = destination / "raw"
    capture = json.loads((raw / "capture.json").read_bytes())
    native = json.loads((raw / "native-extraction.json").read_bytes())
    review_path = destination / "reviewed-pages.json"
    review_bytes = review_path.read_bytes()
    review = json.loads(review_bytes)
    if review["pdf_sha256"] != capture["pdf_sha256"]:
        raise ValueError("Review and capture refer to different PDFs")
    pages = review["pages"]
    if [page["viewer"] for page in pages] != capture["viewer_pages"]:
        raise ValueError("Review does not cover the ordered captured selection")
    if len(pages) >= capture["pdf_page_count"]:
        raise ValueError("This script only composes incomplete PDF excerpts")
    source = native["document"]["source"]
    if source["content_hash"] != capture["pdf_sha256"]:
        raise ValueError("Native evidence was captured from another PDF")
    identity = source["source_id"]
    sections: list[DocumentSection] = []
    provenance: list[SourceReference] = []
    registry = []
    output: list[str] = []
    machine: list[str] = []
    for page in pages:
        viewer = page["viewer"]
        original = page["original"]
        reprint = page["reprint"]
        index = viewer - 1
        heading = f"Printed p. {original} (viewer {viewer}; reprint {reprint})"
        native_page = native["document"]["pages"][index]
        if native_page["page_index"] != index:
            raise ValueError(f"Unexpected native evidence order for {heading}")
        (image_block,) = native_page["blocks"]
        (span,) = image_block["source_spans"]
        if (
            image_block["kind"] != "image"
            or span["source_id"] != identity
            or span["source_blob_id"] != source["blob_id"]
            or span["page_index"] != index
            or span["bounding_box"]
            != [0.0, 0.0, native_page["width"], native_page["height"]]
        ):
            raise ValueError(
                f"No unique full-page image evidence for {heading}"
            )
        evidence = SourceReference(
            source_identity=identity, span_id=image_block["block_id"]
        )
        provenance.append(evidence)
        stem = f"viewer-{viewer:0{len(str(capture['pdf_page_count']))}d}"
        image = raw / f"{stem}.png"
        registry.append(
            {
                "id": evidence.span_id,
                "span": span,
                "coordinate_system": native_page["coordinate_system"],
                "viewer_page": viewer,
                "original_page": original,
                "reprint_page": reprint,
                "review_image": image.relative_to(destination).as_posix(),
                "review_image_sha256": sha256(image.read_bytes()).hexdigest(),
            }
        )
        output.extend((heading, page["running_header"]))
        machine.extend(
            (heading, (raw / f"{stem}.ocr.txt").read_text(encoding="utf-8"))
        )
        blocks: list[Paragraph | DisplayMath | DocumentSection] = [
            paragraph(page["running_header"], evidence)
        ]
        indexed_blocks = list(enumerate(page["blocks"], start=1))

        def compose_blocks(
            entries: list[tuple[int, dict[str, str]]],
            viewer: int = viewer,
            evidence: SourceReference = evidence,
        ) -> tuple[Paragraph | DisplayMath | DocumentSection, ...]:
            result: list[Paragraph | DisplayMath | DocumentSection] = []
            for i, (position, block) in enumerate(entries):
                kind = block["kind"]
                text = block["text"]
                output.append(text)
                if kind == "display":
                    result.append(
                        DisplayMath(
                            expression=block["latex"],
                            notation=MathNotation.LATEX,
                            math_profile_id=MATH_PROFILE,
                            label=block["label"],
                            source_references=(evidence,),
                        )
                    )
                elif kind == "heading":
                    result.append(
                        DocumentSection(
                            id=block.get(
                                "section_id",
                                f"viewer-{viewer}-heading-{position}",
                            ),
                            title=text,
                            content=compose_blocks(entries[i + 1 :]),
                            source_references=(evidence,),
                        )
                    )
                    break
                elif kind in {"paragraph", "note"}:
                    result.append(paragraph(text, evidence))
                else:
                    raise ValueError(f"Unexpected review block kind: {kind}")
            return tuple(result)

        blocks.extend(compose_blocks(indexed_blocks))
        sections.append(
            DocumentSection(
                id=f"viewer-page-{viewer}",
                title=heading,
                content=tuple(blocks),
                source_references=(evidence,),
            )
        )
    revision = {
        "review_sha256": sha256(review_bytes).hexdigest(),
        "composer_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "composer_version": VERSION,
        "evidence": registry,
    }
    digest = sha256(json.dumps(revision, sort_keys=True).encode()).hexdigest()
    transcript = SemanticTranscript(
        id=review["document_id"],
        title=review["title"],
        sections=tuple(sections),
        source_identity=identity,
        transcript_identity=f"transcript:sha256:{digest}",
        provenance=tuple(provenance),
        source_span_ids=tuple(item.span_id for item in provenance),
        complete=False,
        limitations=tuple(review["limitations"]),
    )
    wire = transcript.to_json()
    mapping = json.loads(wire)
    Draft202012Validator(json.loads(args.schema.read_bytes())).validate(mapping)
    if SemanticTranscript.from_json(wire) != transcript:
        raise ValueError("Semantic transcript round trip changed the record")
    write_json(
        destination / "transcript.semantic.json",
        (json.dumps(mapping, ensure_ascii=False, indent=2) + "\n").encode(
            "utf-8"
        ),
    )
    write_json(
        destination / "source-evidence.json",
        (json.dumps(revision, ensure_ascii=False, indent=2) + "\n").encode(
            "utf-8"
        ),
    )
    with (destination / "transcript.md").open("x", encoding="utf-8") as view:
        view.write(MarkdownDocumentRenderer().render(document=transcript))
    write_json(
        destination / "reviewed.txt", ("\n\n".join(output) + "\n").encode()
    )
    write_json(
        destination / "candidate.txt", ("\n\n".join(machine) + "\n").encode()
    )


if __name__ == "__main__":
    main()
