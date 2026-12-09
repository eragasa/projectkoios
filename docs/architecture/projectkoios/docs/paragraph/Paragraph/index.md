<!-- Generated from specs/json/architecture/projectkoios/docs/paragraph/Paragraph/index.json. -->

# Class Paragraph

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/paragraph/Paragraph/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/paragraph/Paragraph/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/paragraph/Paragraph/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.paragraph.paragraph`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `4c08eff96a3c6e760a7acc76f8aa49b13b5fbd812ddb724028cf5feed7b73cba`

## Current contract

`Paragraph` is the complete frozen semantic paragraph value; no separate base class exists. It contains a nonempty immutable tuple of text or `InlineCitation` parts, validates inline equation delimiters, and delegates citation resolution to an optional `Bibliography` during Markdown or LaTeX rendering.

## Evidence

- `python/test/projectkoios/docs/test__Paragraph.py` covers ordered text, inline mathematics, citation styles, bibliography delegation, and LaTeX citation commands.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/paragraph.py`
