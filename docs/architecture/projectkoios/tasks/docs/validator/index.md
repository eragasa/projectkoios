<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/validator/index.json. -->

# Module projectkoios.tasks.docs.validator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/validator/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/docs/validator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/validator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `1d096b2cab9e4cd8eace4a5e2f3e0f38e271c40703cdfefeb61e6147508d76c5`

## Current responsibility

The module validates one configured Tasks source against the pinned schema, reconstructs its semantic document, and verifies every requirements source against exact repository bytes.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| ValidatedTasksDocument | Correlates the semantic document, source bytes, and rendering context. |
| TasksDocumentValidator | Owns configured schema, semantic, containment, and source-evidence validation. |

## Source mapping

- src/python/projectkoios/tasks/docs/validator.py
