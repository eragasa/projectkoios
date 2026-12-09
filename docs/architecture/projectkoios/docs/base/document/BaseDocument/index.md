<!-- Generated from specs/json/architecture/projectkoios/docs/base/document/BaseDocument/index.json. -->

# Deprecated class BaseDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/base/document/BaseDocument/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/base/document/BaseDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/base/document/BaseDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.base.document.base-document`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `2c74ac046b6436d055696be16abd6b4e17b7d4a4f954a637c978334d91ee6968`

## Deprecated contract

BaseDocument is the legacy generic boundary coupling semantic document state to Markdown and LaTeX methods. It remains importable for migration and is documented as deprecated. New code uses BaseSemanticDocument and the concrete renderer-neutral SemanticDocument.

## Evidence

- Existing BaseDocument and document-family tests preserve compatibility behavior.
- `python/test/projectkoios/docs/semantic/test__SemanticDocument.py` proves the replacement owns no rendering methods.

## Navigation

- [Module](../index.md)
- [Replacement](../../semantic_document/BaseSemanticDocument/index.md)

## Source mapping

- `python/src/projectkoios/docs/base/document.py`
