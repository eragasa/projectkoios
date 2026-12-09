<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json. -->

# Class TasksDocumentValidator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.validator.tasks-document-validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `e5a56ccfbbb18efc70c63a8c924c8f58dc5c2f82ac22d5a4db0626d9ffa5eff4`

## Current responsibility

TasksDocumentValidator consumes the configured Tasks family, validates one selected JSON source against the local pinned schema, reconstructs TasksDocumentIndex, and verifies every requirements source against exact contained repository bytes.

## Validation boundary

- Inputs are regular non-symlinked files within the shared JSON byte bound.
- Schema and semantic validation fail closed before rendering.
- Source material paths remain repository-relative and contained.
- Declared source hashes and byte counts must match current exact bytes.

## TypeScript source mirror

The Node-only TypeScript class applies the same bounded strict-JSON, schema, semantic reconstruction, containment, regular-file, SHA-256, and byte-count checks without importing rendering or Bootstrap application behavior.

- `typescript/src/projectkoios/tasks/docs/validator.ts`
- `typescript/tests/projectkoios/tasks/docs/tasks_document_validator.test.ts`
- `fixtures/tasks/source-evidence/`
- `fixtures/tasks/duplicate-member.json`
