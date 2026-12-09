<!-- Generated from specs/json/architecture/projectkoios/docs/code/CodeBlock/index.json. -->

# Class CodeBlock

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/code/CodeBlock/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/code/CodeBlock/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/code/CodeBlock/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.code.code-block`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9791a242be13db76dd78176b7153dd64ee55aa1fbc269282b7ca11ca2104afb9`

## Current contract

`CodeBlock` is a frozen, slotted `DataObjectModel` representing nonempty source text and an optional syntax-language name. A language begins with an alphanumeric character and then uses only alphanumerics, `_`, `+`, `.`, or `-`. The value does not execute, parse, format, or validate the represented program.

## Rendering behavior

- `to_md()` selects a backtick fence longer than every source backtick run, preserves source text, includes the optional language, and ends with one newline.
- `to_tex()` emits a deterministic `verbatim` environment and rejects source containing the literal terminator rather than rewriting it.

## Evidence

- `python/test/projectkoios/docs/test__CodeBlock.py` covers validation, source preservation, collision-safe fences, LaTeX rendering, and terminator rejection.
- Architecture and Policy renderer tests cover structured block composition.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/code.py`
