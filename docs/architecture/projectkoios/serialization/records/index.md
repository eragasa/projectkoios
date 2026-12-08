<!-- Generated from specs/json/architecture/projectkoios/serialization/records/index.json. -->

# Module projectkoios.serialization.records

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/records/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/records/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/records/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.records`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `57a68f6adfe9843c0aea63990d0039fbf177c1305b1a55cb54ced2772a24f845`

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

- `python/src/projectkoios/serialization/records.py`
- `src/typescript/projectkoios/serialization/records.ts`
