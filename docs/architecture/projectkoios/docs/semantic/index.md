<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/index.json. -->

# Subpackage projectkoios.docs.semantic

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/index.json`](../../../../../specs/json/architecture/projectkoios/docs/semantic/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `bdabed581a6161e16e0bbc49e07955be1f0ba6777c207bb38ebcac1f2e83eed8`

## Current responsibility

The subpackage owns the closed presentation-neutral semantic record algebra and its exact public mapping reconstruction. SemanticRecordCodec uses a bounded annotation sieve, explicit discriminators for semantic unions, and canonical Task record reconstruction.

Text, citations, source references, bibliography entries, document blocks, and complete documents remain immutable values. Block records share the semantic.blocks namespace; document and transcript roots remain direct semantic modules. No record interprets LaTeX or performs rendering, extraction, layout, persistence, workflow, or publication effects.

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

- [Semantic document](document/index.md)
- [Semantic transcript](transcript/index.md)
- [Document blocks](blocks/index.md)
- [Bibliographies](bibliographies/index.md)
- [Parent package](../index.md)

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_algebra.py`
- `specs/json/docs/semantic-document/schema/v1/schema.json`

## Source mapping

- `python/src/projectkoios/docs/semantic/`
