<!-- Generated from specs/json/architecture/projectkoios/serialization/enums/index.json. -->

# Module projectkoios.serialization.enums

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/enums/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/enums/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/enums/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.enums`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `1f52a1e80e9a2a22e1a35bfc5400552e9cd7fb24f0258c4188851e50cf32a8a6`

## Current responsibility

The module owns behavior for ordinary closed enum vocabularies whose stable wire representation is an exact string. Python uses ordinary `Enum` subclasses without `str` inheritance; TypeScript uses frozen class members declared by each concrete owner. Both leave concrete vocabularies with domain owners.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `StrWireEnum` | Validate string-valued members and convert exact labels explicitly in both directions. |

## Navigation

- [`StrWireEnum`](StrWireEnum/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/serialization/enums.py`
- `typescript/src/projectkoios/serialization/enums.ts`
