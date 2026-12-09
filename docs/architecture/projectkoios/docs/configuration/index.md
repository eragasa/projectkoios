<!-- Generated from specs/json/architecture/projectkoios/docs/configuration/index.json. -->

# Module projectkoios.docs.configuration

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/configuration/index.json`](../../../../../specs/json/architecture/projectkoios/docs/configuration/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/configuration/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.configuration`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7af5a97ea74916a6514eddef1998468615656fef4ec8983db15aa59d2e98585a`

## Current responsibility

The module owns the closed Architecture, Policy, and Tasks family inventory and repository-relative routing from authoritative JSON sources to generated Markdown outputs. It derives deterministic source discovery, output mirroring, pinned schema trees, canonical rendering commands, and optional named link roots from validated configuration. Every JSON file below a family's schema subtree is excluded from document discovery and direct rendering.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `DocumentFamilyName` | Full operator-facing family names: Architecture, Policy, and Tasks. |
| `DocumentType` | Closed semantic implementation selection for the three families. |
| `DocumentRenderingContext` | One source path, derived output path, canonical render command, and validated named link roots. |
| `DocumentFamily` | Validated roots, schema, discovery, containment, path mirroring, and named-link context for one family. |
| `DocumentFamilyConfiguration` | Unique complete family inventory with exact lookup, named link roots, and mapping reconstruction. |

## Navigation

- [`DocumentFamilyName`](DocumentFamilyName/index.md)
- [`DocumentType`](DocumentType/index.md)
- [`DocumentRenderingContext`](DocumentRenderingContext/index.md)
- [`DocumentFamily`](DocumentFamily/index.md)
- [`DocumentFamilyConfiguration`](DocumentFamilyConfiguration/index.md)
- [Named link roots](../link_roots/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/docs/configuration.py`
- `specs/json/document-families/configuration.json`
- `specs/json/document-families/schema/v0/schema.json`
