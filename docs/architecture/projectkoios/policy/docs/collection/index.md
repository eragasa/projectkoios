<!-- Generated from specs/json/architecture/projectkoios/policy/docs/collection/index.json. -->

# Module projectkoios.policy.docs.collection

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/collection/index.json`](../../../../../../specs/json/architecture/projectkoios/policy/docs/collection/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/collection/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.collection`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `1ffdf9975f1ccafc4db82237e64240e25982beeba45c193a34e2e1f0bdf04540`

## Current responsibility

The module owns exact Policy collection references, recursive nested collection nodes, the authoritative root collection document, global identity invariants, resolution state, semantic sections, traversal, and lookup. Generated-file provenance remains renderer-owned.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `PolicyDocumentBinding` | Retain exact source reference fields plus optional correlated resolution to a leaf document and output path. |
| `PolicyCollection` | Represent one nested homogeneous branch-or-leaf collection node. |
| `PolicyDocumentCollection` | Represent the authoritative collection root as `BaseDocument[PolicyDocumentSection]` with exact JSON and derived universal sections. |

## Navigation

- [`PolicyDocumentBinding`](PolicyDocumentBinding/index.md)
- [`PolicyCollection`](PolicyCollection/index.md)
- [`PolicyDocumentCollection`](PolicyDocumentCollection/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/policy/docs/collection.py`
- `specs/json/policy/policy.json`
