<!-- Generated from specs/json/architecture/projectkoios/tasks/base/Task/index.json. -->

# Class Task

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/base/Task/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/base/Task/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/base/Task/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.base.task`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `8a09a362e680c14f45f568a8ffc2bc06ef8bd3721d153f7d1cc6bd252ed89567`

## Current contract

Task is a frozen, slotted DataObjectModel for one bounded non-executable task. It owns task_id, title, objective, ordered inputs, ordered outputs, ordered acceptance statements, and ordered non-goals.

The task_id is a manually chosen lowercase semantic slug. Statement inventories are immutable tuples of unique nonempty strings, and non_goals is nonempty. Exact mapping reconstruction rejects missing or additional fields and performs no coercion.

## YAGNI boundary

- Source provenance is not a generic Task field; document or specialized records may own it when required.
- Changes, value, estimate, development phase, review gates, and specialization-specific fields remain outside Task.
- Task does not execute, schedule, authorize, persist, prioritize, or infer readiness.

## Specialization

DevelopmentTask specializes Task while preserving its existing development-specific changes, value, estimate, source bindings, and canonical wire mapping. ArchitectureTask and ImplementationTask are zero-additional-field DevelopmentTask specializations whose class identity communicates the reviewed deliverable kind.

## Navigation

- [Parent module](../index.md)
- [Tasks package](../../index.md)

## Source and test mapping

- `src/python/projectkoios/tasks/base.py`
- `src/python/projectkoios/tasks/docs/index.py`
- `tests/projectkoios/tasks/base/test__Task.py`
- `tests/projectkoios/tasks/docs/test__TasksDocumentIndex.py`
