<!-- Generated from specs/json/architecture/projectkoios/repository/base/index.json. -->

# Module projectkoios.repository.base

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/base/index.json`](../../../../../specs/json/architecture/projectkoios/repository/base/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/base/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.base`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `0357d62aeeaaaf1f0138084bec6f9480840cb518145f237519e7e1ed82200e04`

## Current responsibility

The module defines immutable generic repository and worktree identities. Python uses frozen, slotted `DataObjectModel` records, and TypeScript source-mirrors the same classes as runtime-frozen records. Both retain supplied identity values without filesystem access, Git commands, URL parsing, path normalization, or policy inference.

A repository is path-free logical identity. A worktree composes that identity with one local root instead of inheriting from `Repository`, so multiple worktree values may refer to the same repository identity. The module name remains exactly `repository/base`; Python `Path` state maps to an exact supplied TypeScript string. The TypeScript module is the implementation behind the explicit `@projectkoios/tasks/repository/base` package export.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `Repository` | Identify one logical repository independently of any local checkout. |
| `RepositoryWorktree` | Identify one local worktree by composing a repository identity with a root path. |

## Navigation

- [`Repository`](Repository/index.md)
- [`RepositoryWorktree`](RepositoryWorktree/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/repository/base.py`
- `src/typescript/projectkoios/repository/base.ts`

## Evidence mapping

- `python/test/projectkoios/repository/base/test__Repository.py`
- `python/test/projectkoios/repository/base/test__RepositoryWorktree.py`
- `tests/typescript/projectkoios/repository/base.test.ts`
