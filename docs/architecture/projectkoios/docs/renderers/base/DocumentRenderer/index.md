<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json. -->

# Class DocumentRenderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/base/DocumentRenderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers.base.document-renderer`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `a8847f4ffa6f23d813827251dbe42cb64c726e99be6d62d320db621cbd8bfc47`

## Current contract

DocumentRenderer[RenderedT] is an abstract presentation derivation boundary. rendering_target() identifies the closed presentation target and render(document=...) consumes the closed RenderableSemanticDocument union of SemanticDocument v1 and SemanticDocumentV2 without owning semantic serialization or composition.

## Navigation

- [Module](../index.md)
- [Renderer package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/renderers/base.py`
