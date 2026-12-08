<!-- Generated from specs/json/architecture/projectkoios/docs/code/index.json. -->

# Module projectkoios.docs.code

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/code/index.json`](../../../../../specs/json/architecture/projectkoios/docs/code/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/code/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.code`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9f47aee9431ae8876a9e848454cbaca5e29b656f8b4a505e788a29a28917d656`

## Current responsibility

The module owns the format-neutral semantic representation of a source-code block. It preserves source text and an optional syntax-language name without executing, parsing, formatting, or otherwise interpreting the represented program.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `CodeBlock` | Immutable nonempty source text with an optional syntax-language name and deterministic Markdown/LaTeX rendering. |

## Family consumption

Architecture and Policy rendering compose `CodeBlock` for structured code blocks. `MermaidDiagram` also delegates its Markdown fence construction to this primitive. Tasks uses its own task-specific renderer and does not consume it.

## Navigation

- [`CodeBlock`](CodeBlock/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/docs/code.py`
