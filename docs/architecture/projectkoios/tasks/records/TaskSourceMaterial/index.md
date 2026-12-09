<!-- Generated from specs/json/architecture/projectkoios/tasks/records/TaskSourceMaterial/index.json. -->

# Class TaskSourceMaterial

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/records/TaskSourceMaterial/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/records/TaskSourceMaterial/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/records/TaskSourceMaterial/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.records.task-source-material`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `84d495044792d020c54d3ed8093030add44077f5e2b8964640321cdd074f19c6`

## Current contract

TaskSourceMaterial is a frozen, slotted DataObjectModel identifying one human-readable source ID, repository-relative path, role, exact SHA-256, and byte count. The configured validator verifies the declared bytes before rendering.

## Evidence

- python/test/projectkoios/tasks/docs/test__TasksDocumentValidator.py
- python/src/projectkoios/tasks/records.py

## TypeScript source mirror

The TypeScript class preserves the same semantic source identifier, requirements_source role, repository path, lowercase SHA-256, and nonnegative safe-integer byte count.

- `src/typescript/projectkoios/tasks/docs/index.ts`
- `tests/typescript/projectkoios/tasks/docs/task_records.test.ts`
- `tests/typescript/projectkoios/tasks/docs/tasks_document_index.test.ts`
- `fixtures/tasks/`
