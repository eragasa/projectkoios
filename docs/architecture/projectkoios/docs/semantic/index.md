<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/index.json. -->

# Subpackage projectkoios.docs.semantic

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/index.json`](../../../../../specs/json/architecture/projectkoios/docs/semantic/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic`
- Architecture version: `0.3.0`
- Status: **Draft**
- Source SHA-256: `a9c2e2c1f22c1bff8c9c471e2bd29fd826d9ae5150f437f1c946e82b63c6fee3`

## Current responsibility

The subpackage owns the closed presentation-neutral semantic record algebra. Python remains authoritative for exact public mapping reconstruction through SemanticRecordCodec. The private TypeScript package exposes runtime-frozen DataObject counterparts through `@projectkoios/tasks/semantic` without adding a TypeScript codec, schema generator, or renderer.

Text, citations, source references, bibliography entries, document blocks, and complete documents remain immutable values in both languages. TypeScript constructor inputs use camelCase while retaining the same discriminators, closed unions, cardinality bounds, and correlated invariants. Block records share the Python semantic.blocks namespace; document and transcript roots remain direct semantic modules. No record interprets LaTeX or performs rendering, extraction, layout, persistence, workflow, or publication effects.

The SemanticDocument v1 and SemanticTranscript v1 profiles retain the exact DisplayMath single-expression mapping without environment or visible-tag state. The separately identified v2 profiles use version-matched section and proof unions whose display positions admit only TaggedDisplayMath values with explicit environment, row, numbering, visible-tag, and label state. No owner infers that state from labels, source order, expression content, or position, and every unchanged v1 mapping, schema, reconstruction path, export, and canonical serialization remains exact.

## Composition

```mermaid
flowchart TD
    V1[SemanticDocument v1] --> S1[DocumentSection]
    S1 --> D1[DisplayMath]
    V2[SemanticDocumentV2] --> S2[DocumentSectionV2]
    S2 --> D2[TaggedDisplayMath]
    D2 --> R[Explicit tagged or suppressed rows]
    S1 --> SH[Shared prose lists tables diagrams bibliography and tasks]
    S2 --> SH
    S1 --> S1
    S2 --> S2
```

## Navigation

- [Semantic document](document/index.md)
- [Semantic transcript](transcript/index.md)
- [Document blocks](blocks/index.md)
- [Bibliographies](bibliographies/index.md)
- [Parent package](../index.md)

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_algebra.py`
- `python/test/projectkoios/docs/semantic/test__semantic_document_v2_algebra.py`
- `typescript/tests/projectkoios/docs/semantic/semantic_data_objects.test.ts`
- `specs/json/docs/semantic-document/schema/v1/schema.json`
- `specs/json/docs/semantic-document/schema/v2/schema.json`

## Source mapping

- `python/src/projectkoios/docs/semantic/`
- `typescript/src/projectkoios/docs/semantic/`
