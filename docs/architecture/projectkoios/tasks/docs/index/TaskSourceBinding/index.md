<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceBinding/index.json. -->

# Class TaskSourceBinding

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceBinding/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceBinding/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceBinding/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index.task-source-binding`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9efb1189fa26ee8585579bdacb26a481139f80232a8136ea7d737b16daffed2e`

## Current contract

TaskSourceBinding is a frozen, slotted DataObjectModel linking one task to a declared source ID and a human-reviewable source label. TasksDocumentIndex rejects bindings that do not resolve locally.

## Evidence

- tests/projectkoios/tasks/docs/test__TasksDocumentIndex.py
- src/python/projectkoios/tasks/docs/index.py

## TypeScript source mirror

The TypeScript class preserves the same semantic source reference and nonempty review label with exact snake_case mapping parity.

- `src/typescript/projectkoios/tasks/docs/index.ts`
- `tests/typescript/projectkoios/tasks/docs/task_records.test.ts`
- `tests/typescript/projectkoios/tasks/docs/tasks_document_index.test.ts`
- `fixtures/tasks/`
