<!-- Generated from specs/json/architecture/projectkoios/repository/base/index.json. -->

# Module projectkoios.repository.base

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/base/index.json`](../../../../../specs/json/architecture/projectkoios/repository/base/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/base/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.base`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `d6ff089ea4b9ed5b59aef2ed7cca7863ce071f337fa1e45a642a5d5543ec3e83`

## Current responsibility

The module defines immutable generic repository and worktree identities. Both are concrete `DataObjectModel` records that retain supplied identity values without filesystem access, Git commands, URL parsing, path normalization, or policy inference.

A repository is path-free logical identity. A worktree composes that identity with one local root instead of inheriting from `Repository`, so multiple worktree values may refer to the same repository identity.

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

## Evidence mapping

- `tests/projectkoios/repository/base/test__Repository.py`
- `tests/projectkoios/repository/base/test__RepositoryWorktree.py`
