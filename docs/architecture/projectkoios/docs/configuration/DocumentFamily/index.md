<!-- Generated from specs/json/architecture/projectkoios/docs/configuration/DocumentFamily/index.json. -->

# Class DocumentFamily

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/configuration/DocumentFamily/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/configuration/DocumentFamily/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/configuration/DocumentFamily/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.configuration.document-family`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `923ddda587645264345207a0bad9a9a6c20fa2dfccb46ac6d8b9bc400fbd73d0`

## Current contract

`DocumentFamily` is a frozen, slotted configuration record containing one full family name, closed document type, repository-relative source and output roots, and pinned JSON Schema path. Construction rejects absolute paths, parent traversal, file-shaped roots, and non-JSON schemas.

`source_paths()` discovers JSON sources deterministically while excluding the configured schema. `rendering_context()` enforces source containment, mirrors the relative `.json` path to `.md`, and derives the canonical unified render command. `from_mapping()` requires the exact configuration field inventory.

## Evidence

- `python/test/projectkoios/docs/test__DocumentFamilyConfiguration.py` covers source discovery, schema exclusion, nested output mirroring, and canonical command derivation.
- Architecture, Policy, and Tasks renderer tests consume the configured paths end to end.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/configuration.py`
