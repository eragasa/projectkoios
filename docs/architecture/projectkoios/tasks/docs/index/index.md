<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/index.json. -->

# Module projectkoios.tasks.docs.index

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `0eea877bbcfe3e054558a6360c0a7f7b892e4d28e26d1556ea230462c19d312f`

## Deprecated compatibility responsibility

The module retains the legacy TasksDocumentSection and TasksDocumentIndex rendering model while consumers migrate to projectkoios.docs.semantic.document.SemanticDocument. Both legacy document classes are explicitly deprecated.

Imports of TaskSourceMaterial, TaskSourceBinding, DevelopmentTask, TaskDecompositionEdge, and TaskDependencyEdge remain compatible aliases to projectkoios.tasks.records. New Python code imports the canonical records module directly.

## Dependency boundary

```mermaid
flowchart TD
    R[projectkoios.tasks.records] --> SD[projectkoios.docs.semantic]
    R --> LEGACY[Deprecated tasks.docs.index]
    LEGACY --> OLD[Deprecated legacy docs rendering]
    SD -.- NO[No rendering or execution authority]
```

## Navigation

- [Canonical Task records](../../records/index.md)
- [`TasksDocumentSection`](TasksDocumentSection/index.md)
- [`TasksDocumentIndex`](TasksDocumentIndex/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/tasks/docs/index.py`
- `python/src/projectkoios/tasks/records.py`
