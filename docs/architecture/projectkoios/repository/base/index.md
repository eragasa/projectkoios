<!-- Generated from specs/json/architecture/projectkoios/repository/base/index.json. -->

# Module projectkoios.repository.base

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/base/index.json`](../../../../../specs/json/architecture/projectkoios/repository/base/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/base/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.base`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `dda1f4bf9686229b60b700fc27c0e290b81ee58b32e7fcfb521af5de7ed12671`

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

- `src/python/projectkoios/repository/base.py`
- `src/typescript/projectkoios/repository/base.ts`

## Evidence mapping

- `tests/projectkoios/repository/base/test__Repository.py`
- `tests/projectkoios/repository/base/test__RepositoryWorktree.py`
- `tests/typescript/projectkoios/repository/base.test.ts`
