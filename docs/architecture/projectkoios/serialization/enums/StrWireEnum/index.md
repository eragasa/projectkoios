<!-- Generated from specs/json/architecture/projectkoios/serialization/enums/StrWireEnum/index.json. -->

# Class StrWireEnum

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/enums/StrWireEnum/index.json`](../../../../../../specs/json/architecture/projectkoios/serialization/enums/StrWireEnum/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/enums/StrWireEnum/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.enums.str-wire-enum`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `b05d6ae178105efa3784e3b6ba20c193a733917cdf9c7acce3cacf28d5d94a10`

## Current contract

`StrWireEnum` is an ordinary `Enum`, not a `str` subclass. Concrete member values must be exact built-in strings. `to_wire()` returns that exact value and polymorphic `from_wire()` reconstructs the matching concrete member or rejects an unknown label.

Domain records call these methods explicitly during mapping and reconstruction. The generic typed-value codec does not serialize enums implicitly.

## Evidence

- `tests/projectkoios/serialization/test__StrWireEnum.py` covers ordinary-enum semantics, exact round trips, explicit record conversion, wrong types, unknown labels, and invalid member definitions.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/serialization/enums.py`
