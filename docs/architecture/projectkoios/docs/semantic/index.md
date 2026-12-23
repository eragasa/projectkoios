<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/index.json. -->

# Subpackage projectkoios.docs.semantic

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/index.json`](../../../../../specs/json/architecture/projectkoios/docs/semantic/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic`
- Architecture version: `0.3.0`
- Status: **Draft**
- Source SHA-256: `ae3214a685a4ffefcdbdcd078448d1a9066ef6d1e48062c2670c186de71b7752`

## Current responsibility

The subpackage owns the closed presentation-neutral semantic record algebra. Python remains authoritative for exact public mapping reconstruction through SemanticRecordCodec. The private TypeScript package exposes runtime-frozen DataObject counterparts through `@projectkoios/tasks/semantic` without adding a TypeScript codec, schema generator, or renderer.

Text, citations, source references, bibliography entries, document blocks, and complete documents remain immutable values in both languages. TypeScript constructor inputs use camelCase while retaining the same discriminators, closed unions, cardinality bounds, and correlated invariants. Block records share the Python semantic.blocks namespace; document and transcript roots remain direct semantic modules. No record interprets LaTeX or performs rendering, extraction, layout, persistence, workflow, or publication effects.

The current DisplayMath shape in the SemanticDocument v1 profile retains opaque expression text, notation, a math-profile identity, an optional semantic cross-reference label, and source references. It does not represent a display environment or visible presentation tag, so owners and renderers must not infer either from labels, source order, expression content, or list position. Adding required environment and visible-tag state is a compatibility-sensitive semantic evolution that requires an explicit successor profile or other reviewed version boundary; unchanged v1 mappings and canonical serialization remain exact.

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
- `typescript/tests/projectkoios/docs/semantic/semantic_data_objects.test.ts`
- `specs/json/docs/semantic-document/schema/v1/schema.json`

## Source mapping

- `python/src/projectkoios/docs/semantic/`
- `typescript/src/projectkoios/docs/semantic/`
