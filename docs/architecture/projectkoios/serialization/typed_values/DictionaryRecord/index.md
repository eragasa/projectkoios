<!-- Generated from specs/json/architecture/projectkoios/serialization/typed_values/DictionaryRecord/index.json. -->

# Protocol DictionaryRecord

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/typed_values/DictionaryRecord/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/typed_values/DictionaryRecord/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/typed_values/DictionaryRecord/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.typed-values.dictionary-record`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `554225dbeb4ce0987d3b0dbbac7dddfd01620ba997c87efdd72cbe7330eaf4cf`

## Current contract

`DictionaryRecord` is a structural protocol for values exposing a string-keyed mapping of `SerializableValue`: `to_dict()` in Python and `toDict()` in TypeScript. The typed-value codec recognizes conforming records before tuple, list, and generic mapping handling.

The protocol supplies no identity, mutation, schema, or reconstruction behavior. Record owners remain responsible for their mapping fields and inverse construction.

## Evidence

- `python/test/projectkoios/serialization/test__TypedJsonValueCodec.py` covers nested record normalization through the protocol.
- `BaseTypedRecord` and document records provide production structural implementations.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/serialization/typed_values.py`
- `typescript/src/projectkoios/serialization/typed_values.ts`
