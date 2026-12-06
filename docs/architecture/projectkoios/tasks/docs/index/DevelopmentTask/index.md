<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/DevelopmentTask/index.json. -->

# Class DevelopmentTask

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/DevelopmentTask/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/DevelopmentTask/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/DevelopmentTask/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index.development-task`
- Architecture version: `0.3.0`
- Status: **Draft**
- Source SHA-256: `5f818bee3af868d0a203f8716b1b31e80c24c0b9481136aae30967155d272de3`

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

- `src/typescript/projectkoios/tasks/docs/index.ts`
- `tests/typescript/projectkoios/tasks/docs/task_records.test.ts`
- `tests/typescript/projectkoios/tasks/docs/tasks_document_index.test.ts`
- `fixtures/tasks/`
