<!-- Generated from specs/json/architecture/projectkoios/policy/docs/index/PolicyDocumentSection/index.json. -->

# Class PolicyDocumentSection

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/index/PolicyDocumentSection/index.json`](../../../../../../../specs/json/architecture/projectkoios/policy/docs/index/PolicyDocumentSection/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/index/PolicyDocumentSection/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.index.policy-document-section`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `6043360bb78cf88f1148307823dcba13b88accb6f4fea9e3631a8d7583ea3e9d`

## Current contract

`PolicyDocumentSection` is a frozen specialization of universal `DocumentSection`. Its ordered immutable content contains `Paragraph`, `BulletedList`, `NumberedList`, string-valued `Table`, `CodeBlock`, `MermaidDiagram`, and recursive `PolicyDocumentSection` values.

`from_mapping()` and `to_mapping()` delegate the shared exact Policy/Architecture block wire shape to `StructuredDocumentSectionCodec`; raw source bytes remain validator evidence.

## Boundary

- Policy paragraphs and list items contain text-only `Paragraph` values.
- Policy tables contain string cells.
- Policy code blocks require a language.
- Policy diagrams currently require Mermaid notation.
- A Policy section contains at least one block or child section.

## Evidence

- `tests/projectkoios/policy/docs/test__PolicyDocumentIndex.py` covers all semantic component shapes, recursion, mapping reconstruction, Markdown, and LaTeX.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/policy/docs/index.py`
