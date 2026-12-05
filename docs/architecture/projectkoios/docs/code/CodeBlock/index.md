<!-- Generated from specs/json/architecture/projectkoios/docs/code/CodeBlock/index.json. -->

# Class CodeBlock

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/code/CodeBlock/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/code/CodeBlock/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/code/CodeBlock/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.code.code-block`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `a0a6963f95b3c3bec78fcc8d5ed4f118dc2bc322a18a90e73bb27d71f94e0a24`

## Current contract

`CodeBlock` is a frozen, slotted `DataObjectModel` representing nonempty source text and an optional syntax-language name. A language begins with an alphanumeric character and then uses only alphanumerics, `_`, `+`, `.`, or `-`. The value does not execute, parse, format, or validate the represented program.

## Rendering behavior

- `to_md()` selects a backtick fence longer than every source backtick run, preserves source text, includes the optional language, and ends with one newline.
- `to_tex()` emits a deterministic `verbatim` environment and rejects source containing the literal terminator rather than rewriting it.

## Evidence

- `tests/projectkoios/docs/test__CodeBlock.py` covers validation, source preservation, collision-safe fences, LaTeX rendering, and terminator rejection.
- Architecture and Policy renderer tests cover structured block composition.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/code.py`
