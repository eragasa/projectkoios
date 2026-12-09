<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceMaterial/index.json. -->

# Class TaskSourceMaterial

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceMaterial/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceMaterial/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceMaterial/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index.task-source-material`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `18110c8a04e03291f258c8c89d63938abd124149863a6852e7ddc33dc46bcab9`

## Current contract

TaskSourceMaterial is a frozen, slotted DataObjectModel identifying one human-readable source ID, repository-relative path, role, exact SHA-256, and byte count. The configured validator verifies the declared bytes before rendering.

## Evidence

- python/test/projectkoios/tasks/docs/test__TasksDocumentValidator.py
- python/src/projectkoios/tasks/docs/index.py

## TypeScript source mirror

The TypeScript class preserves the same semantic source identifier, requirements_source role, repository path, lowercase SHA-256, and nonnegative safe-integer byte count.

- `src/typescript/projectkoios/tasks/docs/index.ts`
- `tests/typescript/projectkoios/tasks/docs/task_records.test.ts`
- `tests/typescript/projectkoios/tasks/docs/tasks_document_index.test.ts`
- `fixtures/tasks/`
