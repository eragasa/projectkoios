<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/validator/ValidatedTasksDocument/index.json. -->

# Class ValidatedTasksDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/validator/ValidatedTasksDocument/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/validator/ValidatedTasksDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/validator/ValidatedTasksDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.validator.validated-tasks-document`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `81a5e986c6bea116039eb5b156854d3b54d9e9f25d75eb29d414af05dc31ff72`

## Current contract

ValidatedTasksDocument is a frozen, slotted result that keeps one reconstructed TasksDocumentIndex correlated with the exact authoritative source bytes and configuration-derived rendering context.

The TypeScript mirror defensively copies the exact source bytes and returns a fresh Uint8Array from its accessor so callers cannot mutate the retained validation evidence.

## Source mapping

- python/src/projectkoios/tasks/docs/validator.py
- python/test/projectkoios/tasks/docs/test__TasksDocumentValidator.py
- typescript/src/projectkoios/tasks/docs/validator.ts
- typescript/tests/projectkoios/tasks/docs/tasks_document_validator.test.ts
