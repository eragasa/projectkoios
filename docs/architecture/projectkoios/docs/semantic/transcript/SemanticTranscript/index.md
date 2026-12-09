<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscript/index.json. -->

# Class SemanticTranscript

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscript/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscript/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/transcript/SemanticTranscript/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.transcript.semantic-transcript`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `740087d504872c41266ce734513abbcfbf9723850ab1d3417eac00e428d8e59e`

## Current contract

SemanticTranscript specializes SemanticDocument for diagnostic source-derived semantic evidence. source_identity and transcript_identity are distinct nonempty identities. provenance is a nonempty ordered tuple of SourceReference values, and source_order must exactly equal their ordered span_id values.

complete explicitly records transcript coverage. An incomplete transcript must declare at least one nonempty limitation. Exact public typed-record reconstruction and a separately identified model-first schema preserve the specialization contract.

## Derivation boundary

A final composed document is a newly derived SemanticDocument. Owners do not mutate a transcript in place, erase its diagnostic provenance, or treat transcript rendering as proof of a final accepted document.

## Evidence

- `python/test/projectkoios/docs/semantic/test__SemanticDocument.py`
- `specs/json/docs/semantic-transcript/schema/v1/schema.json`

## Navigation

- [Module](../index.md)
- [Semantic package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/semantic/transcript.py`
