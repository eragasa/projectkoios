<!-- Generated from specs/json/architecture/projectkoios/repository/worktree/index.json. -->

# Module projectkoios.repository.worktree

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/worktree/index.json`](../../../../../specs/json/architecture/projectkoios/repository/worktree/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/worktree/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.worktree`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `51b980768a4e8565de3dec0dcc8464d05eb2c07416fae0c74255816452a71a89`

## Current responsibility

The module source-mirrors one immutable snapshot associating a repository worktree identity with an ordered inventory of authoritative Tasks documents. The snapshot belongs to a worktree rather than to path-free `Repository` identity because task contents vary by checkout and commit.

`RepositoryWorktreeSnapshot` performs no discovery, filesystem access, Git inspection, rendering, transport mapping, workflow execution, or mutation. Callers supply already reconstructed `TasksDocumentIndex` values in authoritative source order.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `RepositoryWorktreeSnapshot` | Associate one exact `RepositoryWorktree` with an immutable source-ordered Tasks document inventory. |

## Package boundary

- Python exports `RepositoryWorktreeSnapshot` from `projectkoios.repository` and `projectkoios.repository.worktree`.
- TypeScript exports `RepositoryWorktreeSnapshot` from `@projectkoios/tasks/repository/worktree`.
- The package subpath exposes no serialization internals or repository discovery behavior.

## Navigation

- [`RepositoryWorktreeSnapshot`](RepositoryWorktreeSnapshot/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/repository/worktree.py`
- `src/typescript/projectkoios/repository/worktree.ts`

## Evidence mapping

- `tests/projectkoios/repository/worktree/test__RepositoryWorktreeSnapshot.py`
- `tests/typescript/projectkoios/repository/worktree.test.ts`
