<!-- Generated from specs/json/architecture/projectkoios/tasks/records/TaskDecompositionEdge/index.json. -->

# Class TaskDecompositionEdge

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/records/TaskDecompositionEdge/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/records/TaskDecompositionEdge/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/records/TaskDecompositionEdge/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.records.task-decomposition-edge`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `89c41588529dcfbf79b1f0c39ab06695a596eeccd3796c8db532be863bad4466`

## Current contract

TaskDecompositionEdge asserts that one child contributes to one composite parent outcome and records the contribution in reviewable prose. It does not imply temporal or prerequisite order.

## Correlated invariants

- Endpoints resolve to declared tasks and are not equal.
- The decomposition graph is acyclic with exactly one root.
- Every task is reachable from the root and every decomposed parent has at least two direct children.
- Shared children remain valid when each contribution is explicit.

## TypeScript source mirror

The TypeScript class preserves the same non-self parent-to-child contribution assertion and exact endpoint mapping.

- `src/typescript/projectkoios/tasks/docs/index.ts`
- `tests/typescript/projectkoios/tasks/docs/task_records.test.ts`
- `tests/typescript/projectkoios/tasks/docs/tasks_document_index.test.ts`
- `fixtures/tasks/`
