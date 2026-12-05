<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/validator/index.json. -->

# Module projectkoios.tasks.docs.validator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/validator/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/docs/validator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/validator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `2fa8c1fc904d0c79d4ef8f2c65ab413a8d4e6504ba4776dbb3cc36a1ea18f0be`

## Current responsibility

The module validates one configured Tasks source against the pinned schema, reconstructs its semantic document, and verifies every requirements source against exact repository bytes.

The Node-only TypeScript validator.ts module source-mirrors the Python validator.py ownership boundary. It rejects malformed or duplicate-member JSON, applies the pinned Draft 2020-12 schema, reconstructs the TypeScript TasksDocumentIndex, and verifies exact contained source bytes.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| ValidatedTasksDocument | Correlates the semantic document, source bytes, and rendering context. |
| TasksDocumentValidator | Owns configured schema, semantic, containment, and source-evidence validation. |

## Source mapping

- src/python/projectkoios/tasks/docs/validator.py
- src/typescript/projectkoios/tasks/docs/validator.ts
- tests/typescript/projectkoios/tasks/docs/tasks_document_validator.test.ts
