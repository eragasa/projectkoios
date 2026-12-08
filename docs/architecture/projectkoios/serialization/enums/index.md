<!-- Generated from specs/json/architecture/projectkoios/serialization/enums/index.json. -->

# Module projectkoios.serialization.enums

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/enums/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/enums/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/enums/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.enums`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7661b24d9365ff00f519e9e5e7e2234801d4a9d1182c2af6a20bc932ee282023`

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
- `src/typescript/projectkoios/serialization/enums.ts`
