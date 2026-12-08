<!-- Generated from specs/json/architecture/projectkoios/serialization/enums/StrWireEnum/index.json. -->

# Class StrWireEnum

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/enums/StrWireEnum/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/enums/StrWireEnum/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/enums/StrWireEnum/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.enums.str-wire-enum`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `6ff67789d456a9d6d1f7d3348825b80eb013d3515d4096dae1fc2fca92a0ae76`

## Current contract

Python `StrWireEnum` is an ordinary `Enum`, not a `str` subclass. TypeScript `StrWireEnum` is an abstract class whose concrete owners declare frozen members. Concrete values must be strings; `to_wire()` / `toWire()` return the exact value and `from_wire()` / `fromWire()` reconstruct the matching concrete member or reject an unknown label.

Domain records call these methods explicitly during mapping and reconstruction. The generic typed-value codec does not serialize enums implicitly.

## Evidence

- `python/test/projectkoios/serialization/test__StrWireEnum.py` covers ordinary-enum semantics, exact round trips, explicit record conversion, wrong types, unknown labels, and invalid member definitions.
- `tests/typescript/projectkoios/serialization/test__StrWireEnum.test.ts` mirrors exact labels, record conversion, and failures.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/serialization/enums.py`
- `src/typescript/projectkoios/serialization/enums.ts`
