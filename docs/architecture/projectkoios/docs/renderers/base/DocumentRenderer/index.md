<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json. -->

# Class DocumentRenderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers.base.document-renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `8bdca78c409e538c44c435f2256716532e3d0541f2972390a1256a6e0768c8bc`

## Current contract

DocumentRenderer[RenderedT] is an abstract presentation derivation boundary. renderer_type() identifies the closed target and render(document=...) consumes a SemanticDocument without owning semantic serialization or composition.

## Navigation

- [Module](../index.md)
- [Renderer package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/renderers/base.py`
