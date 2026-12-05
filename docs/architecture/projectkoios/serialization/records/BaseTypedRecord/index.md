<!-- Generated from specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json. -->

# Class BaseTypedRecord

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.records.base-typed-record`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `cda81c93dbfcfe4bdc7848868a5f94866485029b6e0c971bddea3c811f1c33f7`

## Current contract

`BaseTypedRecord` is an abstract boundary that finalizes `to_dict()`, `from_dict()`, `to_json()`, and `from_json()` for one immutable typed record. Concrete classes implement `_mapping()` and polymorphic `_from_mapping()` to own exact fields, explicit enum conversion, and correlated domain invariants.

The base validates only the mapping root and composes `TypedJsonMappingSerializer` and `TypedJsonMappingDeserializer`. It supplies no defaults, performs no filesystem effects, and does not infer a domain schema.

## Evidence

- `tests/projectkoios/serialization/test__StrWireEnum.py` covers dictionary and JSON round trips with explicit enum conversion.
- `tests/projectkoios/policy/docs/test__PolicyDocumentIndex.py` and `tests/projectkoios/tasks/docs/test__TasksDocumentIndex.py` cover production record compositions and reconstruction failures.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/serialization/records.py`
