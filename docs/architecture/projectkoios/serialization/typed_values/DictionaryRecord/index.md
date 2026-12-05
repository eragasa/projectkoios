<!-- Generated from specs/json/architecture/projectkoios/serialization/typed_values/DictionaryRecord/index.json. -->

# Protocol DictionaryRecord

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/typed_values/DictionaryRecord/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/typed_values/DictionaryRecord/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/typed_values/DictionaryRecord/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.typed-values.dictionary-record`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `026c2f250f5b26b7334950b9d323b8750245e08085d6b0dddb8f326252d38444`

## Current contract

`DictionaryRecord` is a runtime-checkable structural protocol for values exposing `to_dict()` as a string-keyed mapping of `SerializableValue`. The typed-value codec recognizes conforming records before tuple, list, and generic mapping handling.

The protocol supplies no identity, mutation, schema, or reconstruction behavior. Record owners remain responsible for their mapping fields and inverse construction.

## Evidence

- `tests/projectkoios/serialization/test__TypedJsonValueCodec.py` covers nested record normalization through the protocol.
- `BaseTypedRecord` and document records provide production structural implementations.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/serialization/typed_values.py`
