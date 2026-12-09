<!-- Generated from specs/json/architecture/projectkoios/tasks/records/index.json. -->

# Module projectkoios.tasks.records

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/records/index.json`](../../../../../specs/json/architecture/projectkoios/tasks/records/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/records/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.records`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `6fb0fc3cb370598bc7b25affb8fd536bf6773a20ca2983671a28e4e68eca64e7`

## Current responsibility

The module is the Python authority for canonical non-executable Task source, development-task, decomposition-edge, and dependency-edge records. It owns exact public mapping reconstruction and wire mappings without depending on document composition or rendering.

Semantic documents may compose these records. The dependency therefore runs from projectkoios.docs.semantic to projectkoios.tasks.records; Task records do not depend on semantic documents. The former projectkoios.tasks.docs.index record imports remain deprecated compatibility aliases.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `TaskSourceMaterial` | Exact repository source identity, hash, and byte count. |
| `TaskSourceBinding` | Reviewable binding from a task statement to a declared source. |
| `DevelopmentTask` | One bounded non-executable development task. |
| `TaskDecompositionEdge` | One non-temporal parent-to-child contribution. |
| `TaskDependencyEdge` | One prerequisite-output to dependent-input relation. |

## Navigation

- [`TaskSourceMaterial`](TaskSourceMaterial/index.md)
- [`TaskSourceBinding`](TaskSourceBinding/index.md)
- [`DevelopmentTask`](DevelopmentTask/index.md)
- [`TaskDecompositionEdge`](TaskDecompositionEdge/index.md)
- [`TaskDependencyEdge`](TaskDependencyEdge/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/tasks/records.py`
