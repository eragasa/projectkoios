<!-- Generated from specs/json/architecture/projectkoios/serialization/index.json. -->

# Subpackage projectkoios.serialization

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/index.json`](../../../../specs/json/architecture/projectkoios/serialization/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `199cdac83510b27549a31284dba467f1f4fd4d1a7bec6b6284001f41bf3cf013`

## Current responsibility

The subpackage provides dependency-free, strict, reversible JSON boundaries for immutable Project Koios records. It owns immutable generic list structures, the supported typed-value inventory, canonical byte representation, explicit tuple envelopes, duplicate-key and nonstandard-number rejection, record reconstruction, and explicit string-wire enum conversion.

The TypeScript modules source-mirror the same six Python module boundaries under `src/typescript/projectkoios/serialization/` without an `index.ts`. Scientific arrays, units, sparse matrices, and scientific-enum registries remain domain-owned and are not part of this package. The package initializer does not aggregate or re-export these contracts.

## Public contract map

| Module | Public symbol | Responsibility |
| --- | --- | --- |
| `contracts.py` | `JsonSerializer`, `JsonDeserializer`, `JsonCodec` | Effect-free abstract JSON boundaries for exact record and wire types. |
| `enums.py` | `StrWireEnum` | Ordinary Enum behavior with exact built-in string wire conversion. |
| `lists.py` | `DataList` | Immutable generic sequence backed by an exact built-in tuple. |
| `typed_values.py` | `JsonScalar`, `JsonValue`, `SerializableValue` | Closed normalized JSON and reversible serializable-value inventories. |
| `typed_values.py` | `DictionaryRecord` | Runtime-checkable structural protocol for records exposing `to_dict()`. |
| `typed_values.py` | `TypedJsonValueCodec` | Recursive typed normalization, reconstruction, and canonical UTF-8 JSON bytes. |
| `mapping_json.py` | `TypedJsonMappingSerializer` | Mapping-root validation and canonical byte serialization through the typed-value codec. |
| `mapping_json.py` | `TypedJsonMappingDeserializer` | Strict byte decoding, typed reconstruction, and mapping-root validation. |
| `records.py` | `BaseTypedRecord` | Final dictionary and canonical-JSON pipeline with domain-owned field mapping and reconstruction. |

## Typed-value representation

`TypedJsonValueCodec.serialize()` preserves JSON scalars and lists, recursively normalizes string-keyed mappings, and invokes `DictionaryRecord.to_dict()` for record-like values. Tuples use one reserved envelope.

```json
{
  "__projectkoios_type__": "tuple",
  "items": []
}
```

Caller-owned mappings may not contain the reserved `__projectkoios_type__` key. A tuple envelope contains exactly the tag and `items` fields; unknown tags and malformed envelopes are rejected. Boolean handling precedes integer handling, mapping keys must be exact built-in strings, and floating values must be finite. Enums require explicit owner-controlled `StrWireEnum.to_wire()` and `from_wire()` conversion.

## Canonical and strict JSON flow

```text
SerializableValue
  -> TypedJsonValueCodec.serialize()
  -> normalized JsonValue
  -> json.dumps(allow_nan=False, indent=2, sort_keys=True)
  -> exactly one terminal newline
  -> UTF-8 bytes
```

Deserialization decodes UTF-8 with `json.loads`, rejects duplicate object keys through an object-pairs hook, rejects `NaN`, `Infinity`, and `-Infinity`, and reconstructs tuples and nested values. Canonical output has sorted object keys, two-space indentation, strict finite numbers, UTF-8 encoding, and one terminal newline.

## Record reconstruction flow

```text
concrete record
  -> BaseTypedRecord.to_dict()
  -> concrete _mapping()
  -> TypedJsonMappingSerializer.serialize()
  -> canonical JSON bytes

canonical JSON bytes
  -> TypedJsonMappingDeserializer.deserialize()
  -> typed mapping with tuples restored
  -> concrete public from_mapping()
  -> BaseTypedRecord post-init validator sieve
  -> validated concrete record
```

`BaseTypedRecord.from_mapping()` is the public owner reconstruction boundary. `to_dict()`, `from_dict()`, `to_json()`, and `from_json()` remain final shared operations, with `from_dict()` delegating to `from_mapping()`. Concrete records own mapping discrimination, enum conversion, and correlated domain invariants. The base owns the closed initialized-field validator sieve and shared serialization pipeline; it supplies no defaults and infers no domain schema.

## Error contract

| Condition | Result |
| --- | --- |
| Unsupported value or non-string mapping key | `TypeError` |
| Reserved metadata key or malformed typed envelope | `ValueError` or `TypeError` according to the invalid field |
| Nonfinite float | `ValueError` |
| Duplicate JSON object key or nonstandard numeric constant | `ValueError` |
| Non-byte typed-value input | `TypeError` |
| Non-mapping root at the mapping boundary | `TypeError` |
| Unknown enum label | `ValueError` |
| Wrong enum string type | `TypeError` |
| Invalid list structure | `TypeError` or `ValueError` according to the violated invariant |
| Concrete record invariant failure | Propagated from public `from_mapping()` or concrete post-init invariants |

## Evidence

- `python/test/projectkoios/serialization/test__TypedJsonValueCodec.py` covers typed round trips, canonical bytes, closed metadata, duplicate keys, and nonstandard numbers.
- `python/test/projectkoios/serialization/test__StrWireEnum.py` covers ordinary-enum behavior, exact wire labels, explicit record conversion, and failure cases.
- `python/test/projectkoios/serialization/test__DataList.py` covers immutable tuple-backed sequence behavior.
- `tests/typescript/projectkoios/serialization/test__TypedJsonValueCodec.test.ts` mirrors typed-value codec evidence.
- `tests/typescript/projectkoios/serialization/test__StrWireEnum.test.ts` mirrors enum and typed-record evidence.
- `tests/typescript/projectkoios/serialization/test__DataList.test.ts` mirrors immutable-list evidence.
- Policy and Tasks document-index tests exercise `BaseTypedRecord` and mapping serialization through production compositions.

## Navigation

- [JSON contracts](contracts/index.md)
- [String-wire enums](enums/index.md)
- [Immutable lists](lists/index.md)
- [Typed values](typed_values/index.md)
- [Mapping JSON](mapping_json/index.md)
- [Typed records](records/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/serialization/contracts.py`
- `src/typescript/projectkoios/serialization/contracts.ts`
- `python/src/projectkoios/serialization/enums.py`
- `src/typescript/projectkoios/serialization/enums.ts`
- `python/src/projectkoios/serialization/lists.py`
- `src/typescript/projectkoios/serialization/lists.ts`
- `python/src/projectkoios/serialization/typed_values.py`
- `src/typescript/projectkoios/serialization/typed_values.ts`
- `python/src/projectkoios/serialization/mapping_json.py`
- `src/typescript/projectkoios/serialization/mapping_json.ts`
- `python/src/projectkoios/serialization/records.py`
- `src/typescript/projectkoios/serialization/records.ts`
