<!-- Generated from specs/json/architecture/projectkoios/docs/collections/DocumentCollection/index.json. -->

# Class DocumentCollection

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/collections/DocumentCollection/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/collections/DocumentCollection/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/collections/DocumentCollection/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.collections.document-collection`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `10a5e2581754d85d04d2a0f9129a6f551a224b9c738fa16a36b6ad094b65aeb6`

## Current contract

`DocumentCollection[DocumentT: BaseDocument[DocumentSection]]` is a frozen immutable sequence retaining document order and enforcing unique nonempty `document_id` values. It provides exact optional and required identity lookup without filesystem discovery.

## Evidence

- `python/test/projectkoios/docs/test__DocumentCollection.py` covers order, positional access, optional and required lookup, and duplicate identity rejection.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/collections.py`
