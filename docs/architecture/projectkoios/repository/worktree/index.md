<!-- Generated from specs/json/architecture/projectkoios/repository/worktree/index.json. -->

# Module projectkoios.repository.worktree

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/worktree/index.json`](../../../../../specs/json/architecture/projectkoios/repository/worktree/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/worktree/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.worktree`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `2fa8e512edf7696abe3c6ea2ea16965e0560b3271391171b74f3c37a0262a819`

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

- `python/src/projectkoios/repository/worktree.py`
- `typescript/src/projectkoios/repository/worktree.ts`

## Evidence mapping

- `python/test/projectkoios/repository/worktree/test__RepositoryWorktreeSnapshot.py`
- `typescript/tests/projectkoios/repository/worktree.test.ts`
