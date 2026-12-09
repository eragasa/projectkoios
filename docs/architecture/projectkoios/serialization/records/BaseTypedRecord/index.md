<!-- Generated from specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json. -->

# Class BaseTypedRecord

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.records.base-typed-record`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `495b5a8c573c3f99d6af69bd358d0ed67794f34bf495d426d6906d51ebc6e473`

## Current contract

Python `BaseTypedRecord` exposes public `from_mapping()` reconstruction and finalizes `to_dict()`, `from_dict()`, `to_json()`, and `from_json()`. Concrete classes own exact `_mapping()` output, public `from_mapping()` decoding, explicit enum conversion, and correlated domain invariants. `from_dict()` remains a supported non-deprecated compatibility name delegating to `from_mapping()`. The legacy protected `_from_mapping()` hook is deprecated and retained only as a temporary downstream fallback; inherited public reconstruction emits `DeprecationWarning` when that fallback is used. TypeScript retains its corresponding `toDict()`, `fromDict()`, `toJson()`, and `fromJson()` operations over concrete protected `mapping()` and static `fromMapping()` hooks.

Python concrete dataclass records inherit `BaseTypedRecord.__post_init__()` automatically when they define no owner-specific post-init behavior. An overriding record calls `super().__post_init__()` once in its cooperative inheritance chain. The method validates every initialized dataclass field against its resolved annotation through a closed ordered sieve. The bounded runtime inventory includes the model-first schema annotation forms—exact Boolean, integer, number, and string primitives; null; unions; Literal values; scalar-valued Enum members; homogeneous lists and tuples; fixed tuples; nested DataObjectModel values; and nested BaseTypedRecord values. PEP 695 TypeAliasType annotations are recursively unwrapped through the same closed sieve. The runtime additionally admits exact bytes plus exact concrete dataclass values used as typed-record in-memory state. Concrete mappings remain responsible for converting bytes or other storage values into the SerializableValue wire inventory. Derived `init=False` fields and owner-specific correlations remain the concrete record's responsibility. Unsupported annotations fail closed.

The base validates only initialized field types and the mapping root. It composes `TypedJsonMappingSerializer` and `TypedJsonMappingDeserializer`, supplies no defaults, performs no filesystem effects, and does not infer a domain schema. JSON Schema field metadata remains artifact-generation authority and is not interpreted as a complete runtime constraint engine by this narrow seam.

## Evidence

- `python/test/projectkoios/serialization/test__BaseTypedRecord.py` covers inherited and cooperative exact-type validation, recursive supported annotations, public mapping reconstruction, the deprecated-hook warning, derived-field ownership, and fail-closed unsupported annotations.
- `python/test/projectkoios/serialization/test__StrWireEnum.py` covers dictionary and JSON round trips with explicit enum conversion.
- `tests/typescript/projectkoios/serialization/test__StrWireEnum.test.ts` covers the source-mirrored TypeScript record pipeline.
- `python/test/projectkoios/policy/docs/test__PolicyDocumentIndex.py` and `python/test/projectkoios/tasks/docs/test__TasksDocumentIndex.py` cover production record compositions and reconstruction failures.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/serialization/records.py`
- `src/typescript/projectkoios/serialization/records.ts`
