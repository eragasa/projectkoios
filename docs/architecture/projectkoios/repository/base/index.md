# Module `projectkoios.repository.base`

## Current responsibility

The module defines the immutable generic identities `Repository` and
`RepositoryWorktree`. Both are concrete `DataObjectModel` records. They retain
supplied identity values without filesystem access, Git commands, URL parsing,
path normalization, or policy inference.

A repository is path-free logical identity. A worktree composes that identity
with one local root instead of inheriting from `Repository`; multiple worktrees
may therefore refer to the same repository value.

## Navigation

- [Class `Repository`](Repository/index.md)
- [Class `RepositoryWorktree`](RepositoryWorktree/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/repository/base.py`

## Test mapping

- `tests/projectkoios/repository/base/test__Repository.py`
- `tests/projectkoios/repository/base/test__RepositoryWorktree.py`
