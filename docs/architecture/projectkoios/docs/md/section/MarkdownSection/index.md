<!-- Generated from specs/json/architecture/projectkoios/docs/md/section/MarkdownSection/index.json. -->

# Class MarkdownSection

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/md/section/MarkdownSection/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/md/section/MarkdownSection/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/md/section/MarkdownSection/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.md.section.markdown-section`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `ed177b410d76077c69956ef9ddfdac3f3ee53815636856999bae9c99a44d138e`

## Current contract

`MarkdownSection` is a frozen `DocumentSection` specialization with a positive heading level. Recursive headings cap at level six. Paragraphs, equations, bullet and numbered lists, tables, code, Mermaid diagrams, and nested sections retain semantic order and use optional bibliography and citation-style context.

## Evidence

- `tests/projectkoios/docs/test__DocumentSection.py` verifies recursive Markdown rendering across the universal component vocabulary.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/md/section.py`
