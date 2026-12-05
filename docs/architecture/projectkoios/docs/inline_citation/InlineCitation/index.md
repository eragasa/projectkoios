<!-- Generated from specs/json/architecture/projectkoios/docs/inline_citation/InlineCitation/index.json. -->

# Class InlineCitation

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/inline_citation/InlineCitation/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/inline_citation/InlineCitation/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/inline_citation/InlineCitation/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.inline-citation.inline-citation`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `b25bc10ce5d60635ad47f51c5fec6c07aa4f1b42b2735b6aa3a774c1e0f01222`

## Current contract

`InlineCitation` is the complete frozen semantic value; no separate base class exists. It retains a nonempty ordered tuple of unique citation keys and an optional nonempty single-line source locator without selecting a human-readable or LaTeX citation style.

## Evidence

- `tests/projectkoios/docs/test__InlineCitation.py` covers ordered identities, optional locators, and duplicate-key rejection.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/inline_citation.py`
