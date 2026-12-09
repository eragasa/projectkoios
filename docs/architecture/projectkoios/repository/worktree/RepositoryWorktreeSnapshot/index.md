<!-- Generated from specs/json/architecture/projectkoios/repository/worktree/RepositoryWorktreeSnapshot/index.json. -->

# Class RepositoryWorktreeSnapshot

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/worktree/RepositoryWorktreeSnapshot/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/worktree/RepositoryWorktreeSnapshot/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/worktree/RepositoryWorktreeSnapshot/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.worktree.repository-worktree-snapshot`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7796b6177bc30efe7f0c1e1f83ee7438fe723b629fa99a72f7832f7aef06119e`

## Current contract

`RepositoryWorktreeSnapshot` is a frozen Python `DataObjectModel` and runtime-frozen TypeScript class that composes one exact `RepositoryWorktree` with zero or more exact `TasksDocumentIndex` values.

| Field | Python type | TypeScript type | Meaning |
| --- | --- | --- | --- |
| `worktree` | `RepositoryWorktree` | `RepositoryWorktree` | Exact local checkout identity whose task contents are represented. |
| `tasks` | `tuple[TasksDocumentIndex, ...]` | `readonly TasksDocumentIndex[]` | Immutable Tasks documents in authoritative source order. |

The snapshot requires exact represented classes, preserves source order, allows an empty task inventory, and rejects duplicate `document_id` / `documentId` values. It does not add task contents to `RepositoryWorktree` or a `tasks` property to `Repository`; both identity records remain independent of commit-varying content.

## Non-responsibilities

- Discover Tasks documents from a filesystem.
- Run Git commands or infer a branch, commit, or worktree registry.
- Render documents, create transport views, execute workflows, or mutate task state.
- Define a broad snapshot framework or authorize any external action.

## Evidence

- `python/test/projectkoios/repository/worktree/test__RepositoryWorktreeSnapshot.py` verifies exact types, emptiness, order, uniqueness, immutability, and canonical Python export.
- `typescript/tests/projectkoios/repository/worktree.test.ts` verifies the same represented invariants, runtime freezing, and exact package export.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/repository/worktree.py`
- `typescript/src/projectkoios/repository/worktree.ts`
