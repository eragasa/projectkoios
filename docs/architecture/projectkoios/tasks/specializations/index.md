<!-- Generated from specs/json/architecture/projectkoios/tasks/specializations/index.json. -->

# Module projectkoios.tasks.specializations

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/specializations/index.json`](../../../../../specs/json/architecture/projectkoios/tasks/specializations/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/specializations/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.specializations`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `e9e8a162f113389c4314865f8b1d657543aa304612f7065a66a78111a30a3974`

## Current responsibility

The module owns zero-additional-field DevelopmentTask specializations that communicate the kind of reviewed deliverable without creating new state, mapping keys, or validation rules.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `ArchitectureTask` | A DevelopmentTask whose deliverable writes or revises architecture. |
| `ImplementationTask` | A DevelopmentTask whose deliverable implements reviewed architecture or source behavior. |

## YAGNI boundary

- Both classes inherit every field, invariant, constructor, and exact mapping from DevelopmentTask.
- Neither class adds architecture content, implementation content, phases, reviews, repositories, source lists, discriminators, provenance, or wire fields.
- Class identity communicates the reviewed deliverable kind; instance state remains the DevelopmentTask contract.

## Navigation

- [`ArchitectureTask`](ArchitectureTask/index.md)
- [`ImplementationTask`](ImplementationTask/index.md)
- [Tasks package](../index.md)

## Source and test mapping

- `src/python/projectkoios/tasks/specializations.py`
- `tests/projectkoios/tasks/specializations/test__TaskSpecializations.py`
