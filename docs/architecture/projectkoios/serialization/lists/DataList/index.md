<!-- Generated from specs/json/architecture/projectkoios/serialization/lists/DataList/index.json. -->

# Class DataList

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/lists/DataList/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/lists/DataList/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/lists/DataList/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.lists.data-list`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `fddb26974977140347c28487f4e7c82d435ae650a5a089f010a31d4ee68ad4b9`

## Current contract

`DataList[ItemT]` is a frozen, slotted `DataObjectModel` and generic immutable `Sequence`. Its `items` field must be an exact built-in tuple. Empty and nonempty values are valid; domain owners impose cardinality and item-type restrictions.

Iteration, integer indexing, and length preserve tuple order. Slice access returns a tuple rather than another `DataList`.

## Evidence

- `tests/projectkoios/serialization/test__DataList.py` covers tuple validation, order, iteration, indexing, slicing, and length.
- `tests/projectkoios/docs/test__BulletedList.py` covers composition by a document structure with domain-owned nonempty constraints.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/serialization/lists.py`
