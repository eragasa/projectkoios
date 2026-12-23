<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/document/SemanticDocumentV2/index.json. -->

# Class SemanticDocumentV2

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/document/SemanticDocumentV2/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/semantic/document/SemanticDocumentV2/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/document/SemanticDocumentV2/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.document.semantic-document-v2`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `d38cbe043c8e5cfdf9999a75c0d6b2aa4fedfa329360cef6d613a950b9c0abcd`

## Current contract

SemanticDocumentV2 is the separately identified renderer-neutral root for the v2 semantic family. It retains the v1 document identity, title, ordering, reconstruction, and canonical serialization invariants while requiring exact DocumentSectionV2 values and the projectkoios.docs.semantic-document:v2 profile.

DocumentSectionV2 and ProofV2 preserve the v1 non-display inventory but replace every display-mathematics position with TaggedDisplayMath. Matching discriminators are profile-scoped; v1 and v2 section or proof values are not mixed.

## Schema and migration boundary

The model-first Draft 2020-12 artifact is specs/json/docs/semantic-document/schema/v2/schema.json. Explicit migration accepts one exact v1 DisplayMath only when the caller supplies the equation environment and a safe visible tag; it preserves the represented expression, notation, profile, label, and provenance and rejects multi-row or bulk inference.

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_v2_algebra.py`
- `typescript/tests/projectkoios/docs/semantic/semantic_data_objects_v2.test.ts`
- `specs/json/docs/semantic-document/schema/v2/schema.json`

## Navigation

- [Document module](../index.md)
- [Semantic package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/semantic/document_v2.py`
- `python/src/projectkoios/docs/semantic/blocks/sections/section_v2.py`
- `python/src/projectkoios/docs/semantic/blocks/proof_v2.py`
- `python/src/projectkoios/docs/semantic/display_math_migration.py`
- `typescript/src/projectkoios/docs/semantic/data_objects.ts`
