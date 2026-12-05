<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceBinding/index.json. -->

# Class TaskSourceBinding

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceBinding/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceBinding/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/TaskSourceBinding/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index.task-source-binding`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `ce6a061b0e2bf93048e2dd61eac2829378d839a35c7876e7173968801e5a535b`

## Current contract

TaskSourceBinding is a frozen, slotted DataObjectModel linking one task to a declared source ID and a human-reviewable source label. TasksDocumentIndex rejects bindings that do not resolve locally.

## Evidence

- tests/projectkoios/tasks/docs/test__TasksDocumentIndex.py
- src/python/projectkoios/tasks/docs/index.py
