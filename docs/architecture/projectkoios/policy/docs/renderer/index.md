<!-- Generated from specs/json/architecture/projectkoios/policy/docs/renderer/index.json. -->

# Module projectkoios.policy.docs.renderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/renderer/index.json`](../../../../../../specs/json/architecture/projectkoios/policy/docs/renderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/renderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `41aa91594afc0a3d7db09afc40918eb71c9913c16b70185f3a64d04186323415`

## Current responsibility

The module adds exact-source provenance to validated semantic Policy leaf and collection documents, enforces repository output containment, and owns exact writes and byte-current checks. Semantic Markdown and LaTeX remain document-owned.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `PolicyDocumentRenderer` | Add provenance to semantic Policy output, then write or check the configured mirror. |

## Navigation

- [`PolicyDocumentRenderer`](PolicyDocumentRenderer/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/policy/docs/renderer.py`
