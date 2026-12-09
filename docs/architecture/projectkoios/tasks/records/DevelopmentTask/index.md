<!-- Generated from specs/json/architecture/projectkoios/tasks/records/DevelopmentTask/index.json. -->

# Class DevelopmentTask

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/records/DevelopmentTask/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/records/DevelopmentTask/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/records/DevelopmentTask/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.records.development-task`
- Architecture version: `0.3.0`
- Status: **Draft**
- Source SHA-256: `7d0c81885f0d82bbe34bca477224955e005fa7dda997bdc08190c9786b575579`

## Current contract

DevelopmentTask is a frozen, slotted specialization of the generic Task record. It reuses generic identity, objective, input, output, acceptance, and non-goal validation while adding development changes, value, estimated size, and compatibility source bindings.

Its manually chosen task_id remains a stable lowercase semantic slug scoped to one task document and does not encode sequence, status, repository, depth, or execution order. Its canonical mapping remains byte-compatible with the current Tasks schema.

## Boundary

- Generic Task owns only fields demonstrated across task specializations.
- DevelopmentTask adds changes, value, estimate, and source bindings for the current development-document use case.
- A task record does not schedule work or grant authorization.
- Human review decides whether the identifier and scope are meaningful.

## Zero-field specializations

- ArchitectureTask means exactly a DevelopmentTask whose deliverable writes or revises architecture.
- ImplementationTask means exactly a DevelopmentTask whose deliverable implements reviewed architecture or source behavior.
- Both inherit the exact DevelopmentTask state, validation, from_mapping(), and to_mapping() without new keys.

## TypeScript source mirror

The TypeScript class preserves the same bounded non-executable task fields, semantic identifiers, unique statement arrays, estimates, and unique source bindings.

- `typescript/src/projectkoios/tasks/docs/index.ts`
- `typescript/tests/projectkoios/tasks/docs/task_records.test.ts`
- `typescript/tests/projectkoios/tasks/docs/tasks_document_index.test.ts`
- `fixtures/tasks/`
