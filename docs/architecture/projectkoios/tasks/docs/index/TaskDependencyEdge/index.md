<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/TaskDependencyEdge/index.json. -->

# Class TaskDependencyEdge

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/TaskDependencyEdge/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/TaskDependencyEdge/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/TaskDependencyEdge/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index.task-dependency-edge`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `dc3f33a144c83fdc2c9067b5949cfd23818749bcb79dc3f150db0fb7d681f34e`

## Current contract

TaskDependencyEdge asserts one direct prerequisite output consumed as one dependent input and records why that relationship is necessary. Presentation order, shared sources, and common decomposition do not create dependency edges.

## Correlated invariants

- Both endpoints resolve to distinct tasks.
- The named output and input exactly match the endpoint task records.
- Endpoint pairs are unique and the dependency graph is acyclic.
- An empty dependency graph is valid and preferable to invented ordering.
