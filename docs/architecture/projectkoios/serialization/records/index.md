<!-- Generated from specs/json/architecture/projectkoios/serialization/records/index.json. -->

# Module projectkoios.serialization.records

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/records/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/records/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/records/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.records`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `06f7ff88f38d3acef0032b80402ae33713a20ff7c85bd6a094b7f8c6aef1273d`

## Current responsibility

The module owns the typed-mapping and canonical-JSON operations shared by immutable records. Concrete records retain ownership of field inventory, enum conversion, reconstruction, and correlated domain invariants. The TypeScript base reuses each concrete class's `fromMapping()` and protected `mapping()` hooks to supply `fromDict()`, `toDict()`, `fromJson()`, and `toJson()`.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `BaseTypedRecord` | Finalize dictionary and JSON boundaries while delegating concrete mapping and reconstruction. |

## Navigation

- [`BaseTypedRecord`](BaseTypedRecord/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/serialization/records.py`
- `src/typescript/projectkoios/serialization/records.ts`
