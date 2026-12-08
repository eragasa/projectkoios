<!-- Generated from specs/json/architecture/projectkoios/serialization/lists/DataList/index.json. -->

# Class DataList

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/lists/DataList/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/lists/DataList/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/lists/DataList/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.lists.data-list`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `0c53099a6a04bedd1a46042db8a4c20ac5944148a0930b91a45be2545ec9ffe0`

## Current contract

Python `DataList[ItemT]` is a frozen, slotted `DataObjectModel` and generic immutable `Sequence` backed by an exact tuple. TypeScript `DataList<ItemT>` copies supplied items into a frozen readonly array because JavaScript has no tuple runtime type. Empty and nonempty values are valid; domain owners impose cardinality and item-type restrictions.

Iteration and length preserve source order. Python supports integer and slice indexing directly; TypeScript supplies `at()` and `slice()`, with slices returned as frozen readonly arrays rather than another `DataList`.

## Evidence

- `python/test/projectkoios/serialization/test__DataList.py` covers tuple validation, order, iteration, indexing, slicing, and length.
- `tests/typescript/projectkoios/serialization/test__DataList.test.ts` covers the corresponding frozen-array sequence behavior.
- `python/test/projectkoios/docs/test__BulletedList.py` covers composition by a document structure with domain-owned nonempty constraints.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/serialization/lists.py`
- `src/typescript/projectkoios/serialization/lists.ts`
