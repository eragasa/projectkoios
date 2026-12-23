<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscriptV2/index.json. -->

# Class SemanticTranscriptV2

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscriptV2/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscriptV2/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscriptV2/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.transcript.semantic-transcript-v2`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `d18d5f25021fc01ad86a98b6f43d893c88232b57d569f3e02a43f270d41808e4`

## Current contract

SemanticTranscriptV2 specializes SemanticDocumentV2 and retains the exact v1 source identity, transcript identity, ordered provenance, source-span correlation, completeness, and limitations invariants under the projectkoios.docs.semantic-transcript:v2 profile.

Its model-first Draft 2020-12 artifact is specs/json/docs/semantic-transcript/schema/v2/schema.json. It admits only DocumentSectionV2 values and does not reinterpret or migrate v1 sections.

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_v2_algebra.py`
- `typescript/tests/projectkoios/docs/semantic/semantic_data_objects_v2.test.ts`
- `specs/json/docs/semantic-transcript/schema/v2/schema.json`

## Navigation

- [Transcript module](../index.md)
- [Semantic package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/semantic/transcript_v2.py`
- `typescript/src/projectkoios/docs/semantic/data_objects.ts`
