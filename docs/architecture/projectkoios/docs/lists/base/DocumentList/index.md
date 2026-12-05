<!-- Generated from specs/json/architecture/projectkoios/docs/lists/base/DocumentList/index.json. -->

# Class DocumentList

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/lists/base/DocumentList/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/lists/base/DocumentList/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/lists/base/DocumentList/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.lists.base.document-list`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `97e7b4f702de26d6bc0a1cf43248ffb85f791026f5f04ac11b5f3d9b9d1a978f`

## Current contract

`DocumentList` is a frozen semantic abstraction containing one nonempty `DataList` of `Paragraph` values. It centralizes list state and validation without assigning marker syntax, ordinal sequence, workflow dependency, priority, or execution authority.

## Evidence

- `tests/projectkoios/docs/test__BulletedList.py` verifies shared inheritance and construction invariants.
- `tests/projectkoios/docs/test__NumberedList.py` verifies the ordinal specialization retains the same item boundary.

## Source mapping

- `src/python/projectkoios/docs/lists/base.py`
