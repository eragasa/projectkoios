# Subpackage `projectkoios.serialization`

## Current responsibility

The subpackage provides dependency-free, strict, reversible JSON boundaries for
immutable Project Koios records. It owns the supported typed-value inventory,
canonical byte representation, explicit tuple envelopes, duplicate-key and
nonstandard-number rejection, record reconstruction, and explicit string-wire
enum conversion.

Scientific array, unit, sparse-matrix, and scientific-enum registries are not
part of this package. Package initializers do not aggregate or re-export the
contracts below.

## Public contract map

| Module | Public symbol | Implementation behavior and invariants |
| --- | --- | --- |
| `contracts.py` | `JsonSerializer[RecordT, WireT]` | Abstract, effect-free `serialize(record)` boundary for JSON `str` or `bytes`; concrete serializers own accepted record types and error policy. |
| `contracts.py` | `JsonDeserializer[RecordT, WireT]` | Abstract, effect-free `deserialize(wire)` boundary; concrete deserializers reconstruct one exact record type. |
| `contracts.py` | `JsonCodec[RecordT, WireT]` | Combines matching serializer and deserializer contracts without adding state or behavior. |
| `enums.py` | `StrWireEnum` | Remains an ordinary `Enum`, not a `str` subclass. Member definitions, `to_wire()`, and `from_wire()` accept exact built-in strings only; unknown labels raise `ValueError`. |
| `typed_values.py` | `JsonScalar`, `JsonValue` | Define the normalized JSON inventory: `None`, exact booleans, integers, finite floats, strings, arrays, and string-keyed objects. |
| `typed_values.py` | `DictionaryRecord` | Runtime-checkable structural protocol for values that expose `to_dict()` before generic normalization. |
| `typed_values.py` | `SerializableValue` | Extends JSON values with nested `DictionaryRecord`, tuple, list, and mapping values. Enums are deliberately absent and require owner-controlled projection. |
| `typed_values.py` | `TypedJsonValueCodec` | Recursively converts the closed typed inventory to and from normalized JSON values and canonical UTF-8 bytes. |
| `mapping_json.py` | `TypedJsonMappingSerializer` | Requires a mapping root and delegates typed normalization plus canonical byte production to `TypedJsonValueCodec`. |
| `mapping_json.py` | `TypedJsonMappingDeserializer` | Decodes strict JSON bytes, restores typed values, and rejects a non-mapping root. It supplies no domain defaults. |
| `records.py` | `BaseTypedRecord` | Finalizes `to_dict()`, `from_dict()`, `to_json()`, and `from_json()` while leaving domain fields and invariants in `_mapping()` and `_from_mapping()`. |

## Typed-value representation

`TypedJsonValueCodec.serialize()` preserves JSON scalars and lists, recursively
normalizes string-keyed mappings, and invokes `DictionaryRecord.to_dict()` for
record-like values. It represents a tuple with the reserved envelope:

```json
{
  "__projectkoios_type__": "tuple",
  "items": []
}
```

The `__projectkoios_type__` key is forbidden in caller-owned mappings so a
caller value cannot be mistaken for codec metadata. The tuple envelope must
contain exactly the tag and `items` fields, `items` must be a JSON array, the
tag must be a built-in string, and unknown tags are rejected.

The supported scalar checks are exact where Python subtype ambiguity matters:
`bool` is handled before `int`, mapping keys must be built-in strings, and all
floating values must be finite. Implicit `Enum` conversion is unsupported;
domain records must explicitly map a `StrWireEnum` through `to_wire()` and
`from_wire()`.

## Canonical and strict JSON flow

```text
SerializableValue
  -> TypedJsonValueCodec.serialize()
  -> normalized JsonValue
  -> json.dumps(allow_nan=False, indent=2, sort_keys=True)
  -> exactly one terminal newline
  -> UTF-8 bytes
```

Deserialization decodes UTF-8 with `json.loads`, rejects duplicate object keys
through an object-pairs hook, and rejects `NaN`, `Infinity`, and
`-Infinity` through `parse_constant`. It then reconstructs tuples and nested
values through `TypedJsonValueCodec.deserialize()`.

Canonical output therefore has sorted object keys, two-space indentation,
strict finite numbers, UTF-8 encoding, and one final newline. Canonical form is
a production guarantee; deserialization also validates any supplied JSON bytes
rather than trusting their producer.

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
  -> BaseTypedRecord.from_dict()
  -> concrete _from_mapping()
  -> validated concrete record
```

The four public `BaseTypedRecord` operations are final. A concrete record owns
its exact field inventory, field types, enum conversion, and correlated domain
invariants. The generic base owns only root-mapping validation and the common
serialization pipeline; it does not add missing fields or infer schemas.

## Error contract

| Condition | Result |
| --- | --- |
| Unsupported value or non-string mapping key | `TypeError` |
| Reserved metadata key or unknown/malformed typed envelope | `ValueError` or `TypeError`, according to the invalid field |
| Nonfinite float during normalization | `ValueError` |
| Duplicate JSON object key or nonstandard numeric constant | `ValueError` |
| Non-byte input to `deserialize_bytes()` | `TypeError` |
| Non-mapping root at the mapping-deserializer boundary | `TypeError` |
| Unknown enum wire label | `ValueError` |
| Non-string enum member or wire value | `TypeError` |
| Concrete record field or invariant failure | Propagated from `_from_mapping()` |

## Test evidence

| Test | Covered contracts |
| --- | --- |
| `tests/projectkoios/serialization/test__TypedJsonValueCodec.py::test__round_trip__nested_values_and_tuples__preserves_types` | Recursive scalar/list/mapping conversion and tuple envelope reconstruction. |
| `tests/projectkoios/serialization/test__TypedJsonValueCodec.py::test__serialize_bytes__mapping_order__is_canonical` | Sorted-key canonical bytes. |
| `tests/projectkoios/serialization/test__TypedJsonValueCodec.py::test__deserialize_bytes__invalid_json_extensions__rejects` | Duplicate-key and nonstandard-number rejection. |
| `tests/projectkoios/serialization/test__TypedJsonValueCodec.py::test__serialize__reserved_tag_and_implicit_enum__rejects` | Reserved metadata and closed type inventory. |
| `tests/projectkoios/serialization/test__TypedJsonValueCodec.py::test__deserialize__unknown_tag__rejects` | Closed typed-envelope vocabulary. |
| `tests/projectkoios/serialization/test__StrWireEnum.py::test__subclass__remains_ordinary_enum_not_string` | Ordinary-enum semantics. |
| `tests/projectkoios/serialization/test__StrWireEnum.py::test__mapping__round_trips_exact_built_in_strings` | Exact string wire conversion. |
| `tests/projectkoios/serialization/test__StrWireEnum.py::test__record__uses_explicit_enum_mapping_conversion` | `BaseTypedRecord` dictionary and JSON flow with owner-controlled enum conversion. |
| `tests/projectkoios/serialization/test__StrWireEnum.py::test__from_wire__rejects_wrong_or_unknown_strings` | Wrong-type and unknown enum labels. |
| `tests/projectkoios/serialization/test__StrWireEnum.py::test__subclass__rejects_non_string_member_values` | Enum-definition invariant. |

## Source mapping

- `src/python/projectkoios/serialization/contracts.py`
- `src/python/projectkoios/serialization/enums.py`
- `src/python/projectkoios/serialization/typed_values.py`
- `src/python/projectkoios/serialization/mapping_json.py`
- `src/python/projectkoios/serialization/records.py`

## Navigation

- [Parent package](../index.md)
