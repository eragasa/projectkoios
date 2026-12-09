<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscript/index.json. -->

# Class SemanticTranscript

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscript/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscript/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscript/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.transcript.semantic-transcript`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `3fd659ec3d84b7c89198a00921fa3558df168d9e534beb808586a2d9383b3fc6`

## Current contract

SemanticTranscript specializes SemanticDocument for diagnostic source-derived semantic evidence. source_identity and transcript_identity are distinct nonempty identities. provenance is a nonempty ordered tuple of SourceReference values whose source_identity values match the transcript source_identity, and source_span_ids must exactly equal their ordered span_id values.

complete explicitly records transcript coverage. An incomplete transcript must declare at least one nonempty limitation. Exact public typed-record reconstruction and a separately identified model-first schema preserve the specialization contract.

## Derivation boundary

A final composed document is a newly derived SemanticDocument. Owners do not mutate a transcript in place, erase its diagnostic provenance, or treat transcript rendering as proof of a final accepted document.

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_algebra.py`
- `specs/json/docs/semantic-transcript/schema/v1/schema.json`

## Navigation

- [Module](../index.md)
- [Semantic package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/semantic/transcript.py`
