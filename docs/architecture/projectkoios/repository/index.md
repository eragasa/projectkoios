# Subpackage `projectkoios.repository`

## Current responsibility

The subpackage owns generic repository identity data objects. It separates one
logical repository from any number of local worktrees without adding Git,
hosting-provider, branch, task, or mutation-policy state.

The package exports `Repository` and `RepositoryWorktree` from
`projectkoios.repository.base`. The provisional plural package
`projectkoios.repositories.models` re-exports the same class objects for import
compatibility. Callers of the former combined `(root, name, remote_url)` record
must migrate the root into a composed `RepositoryWorktree`.

## Navigation

- [Module `projectkoios.repository.base`](base/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/repository/__init__.py`
- `src/python/projectkoios/repository/base.py`

## Test mapping

- `tests/projectkoios/repository/base/test__Repository.py`
- `tests/projectkoios/repository/base/test__RepositoryWorktree.py`
