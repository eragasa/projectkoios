<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json. -->

# Class TasksDocumentValidator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.validator.tasks-document-validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `2a3eb8bd2b0a82f0d5758e69828cff1e52a0051df72495f87e4432d40389245f`

## Current responsibility

TasksDocumentValidator consumes the configured Tasks family, validates one selected JSON source against the local pinned schema, reconstructs TasksDocumentIndex, and verifies every requirements source against exact contained repository bytes.

## Validation boundary

- Inputs are regular non-symlinked files within the shared JSON byte bound.
- Schema and semantic validation fail closed before rendering.
- Source material paths remain repository-relative and contained.
- Declared source hashes and byte counts must match current exact bytes.

## TypeScript source mirror

The Node-only TypeScript class applies the same bounded strict-JSON, schema, semantic reconstruction, containment, regular-file, SHA-256, and byte-count checks without importing rendering or Bootstrap application behavior.

- `src/typescript/projectkoios/tasks/docs/validator.ts`
- `tests/typescript/projectkoios/tasks/docs/tasks_document_validator.test.ts`
- `fixtures/tasks/source-evidence/`
- `fixtures/tasks/duplicate-member.json`
