<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json. -->

# Class DocumentRenderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers.base.document-renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `24d490341a1eac3c315eed998b9a89bfcea1f15c1beaf84d4b264bbdf665ad67`

## Current contract

DocumentRenderer[RenderedT] is an abstract presentation derivation boundary. rendering_target() identifies the closed presentation target and render(document=...) consumes a SemanticDocument without owning semantic serialization or composition.

## Navigation

- [Module](../index.md)
- [Renderer package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/renderers/base.py`
