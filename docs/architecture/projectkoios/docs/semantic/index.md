<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/index.json. -->

# Subpackage projectkoios.docs.semantic

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/index.json`](../../../../../specs/json/architecture/projectkoios/docs/semantic/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `8aea5c38b3cc43557afb8a4a6b2280f2473ba36e9fbd598a50d72404ca6bcbfe`

## Current responsibility

The subpackage owns the closed presentation-neutral semantic record algebra and its exact public mapping reconstruction. SemanticRecordMapping uses a bounded annotation sieve, explicit discriminators for semantic unions, and canonical Task record reconstruction.

Text, citations, source references, opaque math expressions with explicit notation, proof state, bibliography entries, blocks, diagrams, lists, tables, recursive sections, and complete documents remain immutable values. No record interprets LaTeX or performs rendering, extraction, layout, persistence, workflow, or publication effects.

## Composition

```mermaid
flowchart TD
    SD[SemanticDocument] --> S[DocumentSection]
    S --> P[Paragraph]
    S --> M[Opaque math]
    S --> C[Citation and source reference]
    S --> B[Blocks lists tables diagrams proofs]
    S --> BI[Bibliography]
    S --> T[Canonical tasks.records]
    S --> S
```

## Navigation

- [Documents](documents/index.md)
- [Parent package](../index.md)

## Evidence

- `python/test/projectkoios/docs/semantic/test__SemanticDocument.py`
- `specs/json/docs/semantic-document/schema/v1/schema.json`

## Source mapping

- `python/src/projectkoios/docs/semantic/`
