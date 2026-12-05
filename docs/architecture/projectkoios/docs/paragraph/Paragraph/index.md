<!-- Generated from specs/json/architecture/projectkoios/docs/paragraph/Paragraph/index.json. -->

# Class Paragraph

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/paragraph/Paragraph/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/paragraph/Paragraph/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/paragraph/Paragraph/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.paragraph.paragraph`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `39f581a30ecb4bbde80c4f137ce26c0bec47b8331a20baa9c339f23b52e0bc52`

## Current contract

`Paragraph` is the complete frozen semantic paragraph value; no separate base class exists. It contains a nonempty immutable tuple of text or `InlineCitation` parts, validates inline equation delimiters, and delegates citation resolution to an optional `Bibliography` during Markdown or LaTeX rendering.

## Evidence

- `tests/projectkoios/docs/test__Paragraph.py` covers ordered text, inline mathematics, citation styles, bibliography delegation, and LaTeX citation commands.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/paragraph.py`
