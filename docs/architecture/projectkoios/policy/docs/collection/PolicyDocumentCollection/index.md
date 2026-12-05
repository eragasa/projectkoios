<!-- Generated from specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentCollection/index.json. -->

# Class PolicyDocumentCollection

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentCollection/index.json`](../../../../../../../specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentCollection/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentCollection/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.collection.policy-document-collection`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7bfbf8226f55a7a67b7ff6837e01bfddf5bfcb8256a94ab40eb583ab47901af7`

## Current contract

`PolicyDocumentCollection` is the frozen authoritative Policy collection root and inherits `BaseDocument[PolicyDocumentSection]`. Direct fields preserve schema identity, schema version, collection identity, title, and recursive members. Exact JSON reconstruction retains unresolved source references; configured validation resolves every leaf before semantic rendering.

## Inheritance

```text
BaseTypedRecord
  -> BaseDocument[PolicyDocumentSection]
       -> PolicyDocumentCollection

PolicyCollection
  -> nested non-document collection nodes
```

## Semantic output

Resolved members derive `PolicyDocumentSection`, `BulletedList`, and `Table` components that preserve the existing collection-index Markdown. Markdown and LaTeX are document-owned; exact-source provenance, hashing, containment, writing, and checking remain renderer-owned.

## Invariants

- Collection IDs and source paths are globally unique.
- Resolved Policy IDs are globally unique.
- Every nested node is homogeneous and nonempty.
- Semantic rendering rejects unresolved references.
- Collection order is explicit presentation order rather than policy precedence.

## Evidence

- `tests/projectkoios/policy/docs/test__PolicyDocumentCollection.py` covers inheritance, traversal, lookup, uniqueness, and exact JSON behavior.
- `tests/projectkoios/policy/docs/test__PolicyDocumentRenderer.py` verifies byte-current collection Markdown.

## Source mapping

- `src/python/projectkoios/policy/docs/collection.py`
- `specs/json/policy/policy.json`
