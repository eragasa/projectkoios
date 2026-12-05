<!-- Generated from specs/json/architecture/projectkoios/docs/structured_section/index.json. -->

# Module projectkoios.docs.structured_section

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/structured_section/index.json`](../../../../../specs/json/architecture/projectkoios/docs/structured_section/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/structured_section/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.structured-section`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `8fd4c6cc1689f2145f94511cb33f1a6abc4c65e2c808072e754f78f5309eb5fd`

## Current responsibility

The module owns the shared exact Architecture/Policy structured-section JSON collaborator. It reconstructs universal components without owning family document identity, source bytes, filesystem routing, or generated provenance.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `StructuredDocumentMappingReader` | Read exact built-in members without coercion, defaults, or aliases. |
| `StructuredDocumentSectionCodec` | Map the shared closed section/block wire shape to and from universal semantic components. |

## Navigation

- [`StructuredDocumentMappingReader`](StructuredDocumentMappingReader/index.md)
- [`StructuredDocumentSectionCodec`](StructuredDocumentSectionCodec/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/docs/structured_section.py`
