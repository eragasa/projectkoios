<!-- Generated from specs/json/architecture/projectkoios/docs/lists/index.json. -->

# Subpackage projectkoios.docs.lists

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/lists/index.json`](../../../../../specs/json/architecture/projectkoios/docs/lists/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/lists/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.lists`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `b71d3ee1ef088b0e599f1d08e29524c3a283322c539b838d6abb6fc15312383e`

## Current responsibility

The subpackage owns shared immutable paragraph-list state plus distinct non-ordinal and ordinal semantic list specializations. Both retain source order; only `NumberedList` assigns ordinal meaning to item positions.

## Navigation

- [Shared list state](base/index.md)
- [Bulleted lists](bulleted/index.md)
- [Numbered lists](numbered/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/docs/lists/__init__.py`
- `src/python/projectkoios/docs/lists/base.py`
- `src/python/projectkoios/docs/lists/bulleted.py`
- `src/python/projectkoios/docs/lists/numbered.py`
