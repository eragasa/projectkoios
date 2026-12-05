<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json. -->

# Class TasksDocumentValidator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/validator/TasksDocumentValidator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.validator.tasks-document-validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `f3661f9245722c11898a414b21d2a6f75603399517aa84161ee1305e3892f7d0`

## Current responsibility

TasksDocumentValidator consumes the configured Tasks family, validates one selected JSON source against the local pinned schema, reconstructs TasksDocumentIndex, and verifies every requirements source against exact contained repository bytes.

## Validation boundary

- Inputs are regular non-symlinked files within the shared JSON byte bound.
- Schema and semantic validation fail closed before rendering.
- Source material paths remain repository-relative and contained.
- Declared source hashes and byte counts must match current exact bytes.
