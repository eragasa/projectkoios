<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/DevelopmentTask/index.json. -->

# Class DevelopmentTask

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/DevelopmentTask/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/DevelopmentTask/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/DevelopmentTask/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index.development-task`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `233f7a829ae8bdaeb8c01ae9659cc32280bc2e0253affd0a8eab37546ad970fb`

## Current contract

DevelopmentTask is a frozen, slotted non-executable task node. Its manually chosen task_id is a stable lowercase semantic slug scoped to one task document and does not encode sequence, status, repository, depth, or execution order.

## Boundary

- Tasks represent objective, bounded inputs and outputs, changes, acceptance, non-goals, value, estimate, and evidence bindings.
- A task record does not schedule work or grant authorization.
- Human review decides whether the identifier and scope are meaningful.
