<!-- Generated from specs/json/architecture/projectkoios/serialization/typed_values/TypedJsonValueCodec/index.json. -->

# Class TypedJsonValueCodec

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/typed_values/TypedJsonValueCodec/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/typed_values/TypedJsonValueCodec/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/typed_values/TypedJsonValueCodec/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.typed-values.typed-json-value-codec`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `eba513c534307e68106555bc9f0be92b2716d1ef501bdda9fe6a9a1d3bb91334`

## Current contract

`TypedJsonValueCodec` recursively normalizes the closed `SerializableValue` inventory into `JsonValue`, reconstructs typed values, and serializes strict canonical UTF-8 JSON bytes. It uses a reserved tagged envelope for tuples and forbids that metadata key in caller-owned mappings. TypeScript uses frozen arrays for tuple values and unfrozen arrays for list values.

Canonical bytes use sorted keys, two-space indentation, finite standard JSON numbers, and one terminal newline. Decoding rejects duplicate object keys, nonstandard numeric constants, malformed or unknown typed envelopes, and unsupported values. Domain enums are intentionally excluded.

## Evidence

- `python/test/projectkoios/serialization/test__TypedJsonValueCodec.py` covers recursive round trips, tuple restoration, canonical ordering, reserved metadata, duplicate keys, nonstandard numbers, and unknown tags.
- `typescript/tests/projectkoios/serialization/test__TypedJsonValueCodec.test.ts` mirrors that maintained evidence.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/serialization/typed_values.py`
- `typescript/src/projectkoios/serialization/typed_values.ts`
