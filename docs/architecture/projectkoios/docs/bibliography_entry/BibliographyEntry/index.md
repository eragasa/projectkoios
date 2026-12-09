<!-- Generated from specs/json/architecture/projectkoios/docs/bibliography_entry/BibliographyEntry/index.json. -->

# Class BibliographyEntry

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/bibliography_entry/BibliographyEntry/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/bibliography_entry/BibliographyEntry/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/bibliography_entry/BibliographyEntry/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.bibliography-entry.bibliography-entry`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `0dad3fd945f7ffd9a2f58d7aa56aa1440270c2efc78685982cc712dc2c4852af`

## Current contract

`BibliographyEntry` is the semantic abstract document component for one exact citation key and deterministic BibTeX representation. Concrete entry types own their complete bibliographic fields and invariants.

## Evidence

- `python/test/projectkoios/docs/test__Bibliography.py` uses a concrete entry to verify citation-keyed bibliography composition and normalized BibTeX output.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/bibliography_entry.py`
