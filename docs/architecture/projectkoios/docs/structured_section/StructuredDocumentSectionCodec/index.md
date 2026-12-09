<!-- Generated from specs/json/architecture/projectkoios/docs/structured_section/StructuredDocumentSectionCodec/index.json. -->

# Class StructuredDocumentSectionCodec

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/structured_section/StructuredDocumentSectionCodec/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/structured_section/StructuredDocumentSectionCodec/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/structured_section/StructuredDocumentSectionCodec/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.structured-section.section-codec`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `edee04489115f89204e60758d5a6d877694503f0bdb7217b622369c7c8d65897`

## Current contract

`StructuredDocumentSectionCodec[SectionT]` maps the closed recursive Architecture/Policy `title`, `blocks`, and `sections` wire shape to a configured `DocumentSection` specialization. Blocks map to `Paragraph`, `BulletedList`, `NumberedList`, string-valued `Table`, `CodeBlock`, and `MermaidDiagram`.

## Ownership

The codec replaces duplicated family helpers through composition rather than another shared base class. Concrete Architecture and Policy sections retain their nominal types and invoke this collaborator for exact wire behavior.

## Evidence

- `python/test/projectkoios/architecture/docs/test__ArchitectureDocumentIndex.py` and `python/test/projectkoios/policy/docs/test__PolicyDocumentIndex.py` cover every block shape and exact mapping round trips through the shared codec.

## Source mapping

- `python/src/projectkoios/docs/structured_section.py`
