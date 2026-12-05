<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceMaterial/index.json. -->

# Class TaskSourceMaterial

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceMaterial/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceMaterial/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceMaterial/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index.task-source-material`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `d2c0787e86621159429e48ef95002dcd7d2fa276a8e186c266d6ba2b14e00f16`

## Current contract

TaskSourceMaterial is a frozen, slotted DataObjectModel identifying one human-readable source ID, repository-relative path, role, exact SHA-256, and byte count. The configured validator verifies the declared bytes before rendering.

## Evidence

- tests/projectkoios/tasks/docs/test__TasksDocumentValidator.py
- src/python/projectkoios/tasks/docs/index.py
