<!-- Generated from specs/json/architecture/projectkoios/docs/configuration/DocumentType/index.json. -->

# Class DocumentType

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/configuration/DocumentType/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/configuration/DocumentType/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/configuration/DocumentType/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.configuration.document-type`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `5a7de49d78fa43f2ac56941f6e0b49ceffd06d56e1167d3f43b999cf485e7a25`

## Current contract

`DocumentType` is a closed `StrWireEnum` selecting exactly one semantic implementation: `architecture`, `policy`, or `tasks`. Unified CLI dispatch uses this value rather than deriving behavior from filesystem paths.

## Evidence

- `python/test/projectkoios/docs/test__DocumentFamilyConfiguration.py` verifies the Tasks family resolves to the dedicated Tasks document type.
- `tools/render_documents.py` performs closed dispatch over the three enum values.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/configuration.py`
