<!-- Generated from specs/json/architecture/projectkoios/repository/worktree/RepositoryWorktreeSnapshot/index.json. -->

# Class RepositoryWorktreeSnapshot

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/worktree/RepositoryWorktreeSnapshot/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/worktree/RepositoryWorktreeSnapshot/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/worktree/RepositoryWorktreeSnapshot/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.worktree.repository-worktree-snapshot`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `5ed75970ef24b873bed472781b51f9d9bcb883d9731cb6c53414201e77dd8194`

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
- `tests/typescript/projectkoios/repository/worktree.test.ts` verifies the same represented invariants, runtime freezing, and exact package export.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/repository/worktree.py`
- `src/typescript/projectkoios/repository/worktree.ts`
