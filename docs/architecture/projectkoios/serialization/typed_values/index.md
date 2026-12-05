<!-- Generated from specs/json/architecture/projectkoios/serialization/typed_values/index.json. -->

# Module projectkoios.serialization.typed_values

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/typed_values/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/typed_values/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/typed_values/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.typed-values`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `3d4f575e7d3ebbc9429d59cd027c004c3eb0e79591a2a5370df36a2cecea0a4e`

## Current responsibility

The module defines the closed dependency-free serializable-value inventory and its reversible JSON representation. It owns strict canonical UTF-8 bytes, tuple envelopes, duplicate-key rejection, finite-number enforcement, and typed reconstruction.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `JsonScalar` | Normalized JSON scalar types. |
| `JsonValue` | Recursive normalized JSON values with string-keyed objects. |
| `SerializableValue` | JSON values extended with dictionary records, tuples, lists, and mappings. |
| `DictionaryRecord` | Runtime-checkable structural protocol exposing `to_dict()`. |
| `TypedJsonValueCodec` | Normalize, reconstruct, serialize, and deserialize the closed inventory. |

## Representation boundary

The type aliases are documented at module scope rather than as named-type pages. Domain enums, arrays, units, sparse matrices, and scientific registries remain outside this generic inventory.

## Navigation

- [`DictionaryRecord`](DictionaryRecord/index.md)
- [`TypedJsonValueCodec`](TypedJsonValueCodec/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/serialization/typed_values.py`
