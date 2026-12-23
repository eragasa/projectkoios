<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscriptV2/index.json. -->

# Class SemanticTranscriptV2

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscriptV2/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscriptV2/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscriptV2/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.transcript.semantic-transcript-v2`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `a49f3475dde4f1b25bc035d26de4ee4c3b5d01038f26e70a51ee45b13ef10ead`

## Current contract

SemanticTranscriptV2 specializes SemanticDocumentV2 and retains the exact v1 source identity, transcript identity, ordered provenance, source-span correlation, completeness, and limitations invariants under the projectkoios.docs.semantic-transcript:v2 profile.

Its model-first Draft 2020-12 artifact is specs/json/docs/semantic-transcript/schema/v2/schema.json. It admits only DocumentSectionV2 values and does not reinterpret or migrate v1 sections.

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_v2_algebra.py`
- `typescript/tests/projectkoios/docs/semantic/semantic_data_objects.test.ts`
- `specs/json/docs/semantic-transcript/schema/v2/schema.json`

## Navigation

- [Transcript module](../index.md)
- [Semantic package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/semantic/transcript_v2.py`
- `typescript/src/projectkoios/docs/semantic/data_objects.ts`
