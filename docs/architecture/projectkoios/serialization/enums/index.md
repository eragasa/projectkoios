<!-- Generated from specs/json/architecture/projectkoios/serialization/enums/index.json. -->

# Module projectkoios.serialization.enums

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/serialization/enums/index.json`](../../../../../specs/json/architecture/projectkoios/serialization/enums/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/serialization/enums/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.serialization.enums`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `e67a36bc3b0b91753cde61a9955d87f229f4dbc5af4ad485212f62f4f45f198b`

## Current responsibility

The module owns behavior for ordinary closed enums whose stable wire representation is an exact built-in string. It deliberately avoids `str` inheritance and leaves concrete member vocabularies with domain owners.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `StrWireEnum` | Validate string-valued members and convert exact labels explicitly in both directions. |

## Navigation

- [`StrWireEnum`](StrWireEnum/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/serialization/enums.py`
