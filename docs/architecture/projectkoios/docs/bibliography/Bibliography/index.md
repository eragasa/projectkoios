<!-- Generated from specs/json/architecture/projectkoios/docs/bibliography/Bibliography/index.json. -->

# Class Bibliography

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/bibliography/Bibliography/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/bibliography/Bibliography/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/bibliography/Bibliography/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.bibliography.bibliography`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `62edcbeecd38208a1541899ce94cbc9b1e9c5d7fe8dabb1020769e40127ce9a6`

## Current contract

`Bibliography` is the semantic abstract document component for an ordered tuple of `BibliographyEntry` values. It resolves `InlineCitation` values for selected human-readable styles and LaTeX commands and renders complete BibTeX, IEEE, and MLA bibliographies.

The abstraction uses no `Base` prefix because bibliography is the semantic role rather than a specialization-only implementation superclass.

## Evidence

- `tests/projectkoios/docs/test__Bibliography.py` covers entry composition and deterministic BibTeX, IEEE, and MLA outputs.
- `tests/projectkoios/docs/test__Paragraph.py` covers inline and LaTeX citation resolution through a bibliography implementation.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/bibliography.py`
