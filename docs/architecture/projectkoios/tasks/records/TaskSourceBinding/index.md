<!-- Generated from specs/json/architecture/projectkoios/tasks/records/TaskSourceBinding/index.json. -->

# Class TaskSourceBinding

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/records/TaskSourceBinding/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/records/TaskSourceBinding/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/records/TaskSourceBinding/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.records.task-source-binding`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `21bf2199c15c8d14883a2850ec3c1b53e568103374db74f965d09b3fe36fe213`

## Current contract

TaskSourceBinding is a frozen, slotted DataObjectModel linking one task to a declared source ID and a human-reviewable source label. TasksDocumentIndex rejects bindings that do not resolve locally.

## Evidence

- python/test/projectkoios/tasks/docs/test__TasksDocumentIndex.py
- python/src/projectkoios/tasks/records.py

## TypeScript source mirror

The TypeScript class preserves the same semantic source reference and nonempty review label with exact snake_case mapping parity.

- `typescript/src/projectkoios/tasks/docs/index.ts`
- `typescript/tests/projectkoios/tasks/docs/task_records.test.ts`
- `typescript/tests/projectkoios/tasks/docs/tasks_document_index.test.ts`
- `fixtures/tasks/`
