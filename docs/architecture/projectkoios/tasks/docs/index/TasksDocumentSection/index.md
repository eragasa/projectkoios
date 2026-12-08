<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentSection/index.json. -->

# Class TasksDocumentSection

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentSection/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentSection/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentSection/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index.tasks-document-section`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7d8d7d5918b6691abe925777ae8581b667ecbb6bdb8a2a065cf95261795385a4`

## Current contract

`TasksDocumentSection` is a frozen specialization of universal `DocumentSection`. It represents the semantic rendering view derived from task-specific source materials, task nodes, decomposition edges, and dependency edges without adding fields to the existing Tasks wire schema.

## Boundary

- Sections contain universal `Paragraph`, `BulletedList`, `Table`, and recursive `TasksDocumentSection` values.
- Derived sections preserve source order for presentation only.
- Section structure grants no execution, scheduling, dispatch, progress, or authorization semantics.
- Exact source bytes and graph validation remain outside the section value.

## Evidence

- `python/test/projectkoios/tasks/docs/test__TasksDocumentIndex.py` covers inherited section construction, nested task fields, tables, Markdown, and LaTeX.
- `python/test/projectkoios/tasks/docs/test__TasksDocumentRenderer.py` verifies the derived semantic view preserves current generated Markdown bytes.

## Navigation

- [Module](../index.md)
- [`TasksDocumentIndex`](../TasksDocumentIndex/index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/tasks/docs/index.py`
