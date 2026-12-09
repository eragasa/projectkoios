<!-- Generated from specs/json/architecture/projectkoios/docs/structured_section/StructuredDocumentMappingReader/index.json. -->

# Class StructuredDocumentMappingReader

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/structured_section/StructuredDocumentMappingReader/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/structured_section/StructuredDocumentMappingReader/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/structured_section/StructuredDocumentMappingReader/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.structured-section.mapping-reader`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `fb27c1be23968f0a5eb876c323c3c07b7856d735b6fe6f11fc7c2258ef246552`

## Current contract

`StructuredDocumentMappingReader` is a narrowly named non-coercing collaborator for exact structured document mappings. It requires exact keys and exact built-in string, integer, and list values while retaining family-specific diagnostic labels.

## Boundary

- It does not parse bytes or validate JSON Schema.
- It supplies no defaults, aliases, compatibility migrations, or filesystem behavior.
- Family documents retain identity and correlated invariants.

## Source mapping

- `python/src/projectkoios/docs/structured_section.py`
