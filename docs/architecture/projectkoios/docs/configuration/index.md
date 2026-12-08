<!-- Generated from specs/json/architecture/projectkoios/docs/configuration/index.json. -->

# Module projectkoios.docs.configuration

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/configuration/index.json`](../../../../../specs/json/architecture/projectkoios/docs/configuration/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/configuration/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.configuration`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `f9ea1270becee8ed8e6ab91047f0634591f27d874e4f3b1ac6f3e36ddb45876d`

## Current responsibility

The module owns the closed Architecture, Policy, and Tasks family inventory and repository-relative routing from authoritative JSON sources to generated Markdown outputs. It derives deterministic source discovery, output mirroring, pinned schema trees, and canonical rendering commands from validated configuration. Every JSON file below a family's schema subtree is excluded from document discovery and direct rendering.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `DocumentFamilyName` | Full operator-facing family names: Architecture, Policy, and Tasks. |
| `DocumentType` | Closed semantic implementation selection for the three families. |
| `DocumentRenderingContext` | One source path, derived output path, and canonical render command. |
| `DocumentFamily` | Validated roots, schema, discovery, containment, and path mirroring for one family. |
| `DocumentFamilyConfiguration` | Unique complete family inventory with exact lookup and mapping reconstruction. |

## Navigation

- [`DocumentFamilyName`](DocumentFamilyName/index.md)
- [`DocumentType`](DocumentType/index.md)
- [`DocumentRenderingContext`](DocumentRenderingContext/index.md)
- [`DocumentFamily`](DocumentFamily/index.md)
- [`DocumentFamilyConfiguration`](DocumentFamilyConfiguration/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/docs/configuration.py`
- `specs/json/document-families/configuration.json`
- `specs/json/document-families/schema/v0/schema.json`
