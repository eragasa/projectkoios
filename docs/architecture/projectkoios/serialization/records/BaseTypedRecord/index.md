<!-- Generated from specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json. -->

# Class BaseTypedRecord

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.records.base-typed-record`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `d762a69e0481063f653194bd59bc83a1c3db8510c1b5210f22f154017192c9ba`

## Current contract

Python `BaseTypedRecord` finalizes `to_dict()`, `from_dict()`, `to_json()`, and `from_json()` over concrete `_mapping()` and `_from_mapping()` hooks. TypeScript supplies the corresponding `toDict()`, `fromDict()`, `toJson()`, and `fromJson()` operations over concrete protected `mapping()` and static `fromMapping()` hooks. Concrete classes own exact fields, explicit enum conversion, and correlated domain invariants.

The base validates only the mapping root and composes `TypedJsonMappingSerializer` and `TypedJsonMappingDeserializer`. It supplies no defaults, performs no filesystem effects, and does not infer a domain schema.

## Evidence

- `tests/projectkoios/serialization/test__StrWireEnum.py` covers dictionary and JSON round trips with explicit enum conversion.
- `tests/typescript/projectkoios/serialization/test__StrWireEnum.test.ts` covers the source-mirrored TypeScript record pipeline.
- `tests/projectkoios/policy/docs/test__PolicyDocumentIndex.py` and `tests/projectkoios/tasks/docs/test__TasksDocumentIndex.py` cover production record compositions and reconstruction failures.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/serialization/records.py`
- `src/typescript/projectkoios/serialization/records.ts`
