<!-- Generated from specs/json/architecture/projectkoios/tasks/base/index.json. -->

# Module projectkoios.tasks.base

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/base/index.json`](../../../../../specs/json/architecture/projectkoios/tasks/base/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/base/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.base`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `10d6f19b1e80000a03ba2434f0bdfd4945207f064c344aae22db08090cf995ea`

## Current responsibility

The module owns the smallest demonstrated generic non-executable Task record. It validates semantic identity and immutable bounded statements without adding source provenance, development phases, scheduling, authorization, readiness, or runtime persistence.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `Task` | Generic immutable task identity, objective, inputs, outputs, acceptance, and non-goals. |

## Navigation

- [`Task`](Task/index.md)
- [Parent package](../index.md)

## Source and test mapping

- `src/python/projectkoios/tasks/base.py`
- `tests/projectkoios/tasks/base/test__Task.py`
