<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/documents/document/SemanticDocument/index.json. -->

# Class SemanticDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/documents/document/SemanticDocument/index.json`](../../../../../../../../specs/json/architecture/projectkoios/docs/semantic/documents/document/SemanticDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/documents/document/SemanticDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.documents.document.semantic-document`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `7d9133178bbfd3a4d8e1971f448af2cc5fb94917e0bd7eb13454de7b8223d02b`

## Current contract

SemanticDocument is the immutable renderer-neutral root for one identified titled document with a nonempty ordered tuple of DocumentSection values. Its stable profile_id and type discriminators are part of the v1 wire contract.

Public from_mapping(), from_dict(), from_json(), to_dict(), and to_json() preserve exact nested semantic and canonical Task record types. Tuple state is represented as ordinary JSON arrays without private tuple tags.

json_schema() delegates to projectkoios.json_schema.DataObjectSchemaGenerator. The generated Draft 2020-12 artifact is specs/json/docs/semantic-document/schema/v1/schema.json. Correlated semantic invariants remain runtime owner validation rather than unsupported schema claims.

## Specialization boundary

Owner-defined transcript records may specialize SemanticDocument only when they retain explicit source and transcript identity, source order, completeness, provenance, and limitation contracts. A final composed document is a newly derived SemanticDocument value rather than a mutated or demoted transcript.

## Excluded authority

- No Markdown, LaTeX, web, PDF, or BibLaTeX rendering.
- No extraction, OCR, layout, transcript workflow, candidate bibliography, ResearchReport, acceptance, or publication state.
- No duplicate Task or JSON Schema authority.

## Evidence

- `python/test/projectkoios/docs/semantic/test__SemanticDocument.py`
- `specs/json/docs/semantic-document/schema/v1/schema.json`

## Navigation

- [Module](../index.md)
- [Documents package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/semantic/documents/document.py`
