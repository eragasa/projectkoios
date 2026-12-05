<!-- Generated from specs/json/architecture/projectkoios/docs/bibliography_entry/BibliographyEntry/index.json. -->

# Class BibliographyEntry

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/bibliography_entry/BibliographyEntry/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/bibliography_entry/BibliographyEntry/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/bibliography_entry/BibliographyEntry/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.bibliography-entry.bibliography-entry`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `be380e726f05b37b276f951a4ad1dd3a53d10873ca93a987ffb3ba8e6cac7b5f`

## Current contract

`BibliographyEntry` is the semantic abstract document component for one exact citation key and deterministic BibTeX representation. Concrete entry types own their complete bibliographic fields and invariants.

## Evidence

- `tests/projectkoios/docs/test__Bibliography.py` uses a concrete entry to verify citation-keyed bibliography composition and normalized BibTeX output.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/bibliography_entry.py`
