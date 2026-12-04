# Class `RepositoryWorktree`

## Contract

`RepositoryWorktree` is a frozen, slotted `DataObjectModel` representing one
local checkout of a logical `Repository`.

| Field | Type | Meaning |
| --- | --- | --- |
| `repository` | `Repository` | Composed logical repository identity. |
| `root` | `Path` | Local worktree root supplied by the owning boundary. |

The class composes `Repository`; it does not inherit from it. This preserves the
one-to-many relationship in which distinct local roots can share one repository
identity. The generic model retains the supplied `Path` exactly and performs no
filesystem access, canonicalization, `.git` inspection, branch discovery, or
permission inference. Git-specific specializations own those additional
contracts.

## Test evidence

- `tests/projectkoios/repository/base/test__RepositoryWorktree.py::test__RepositoryWorktree__composes_repository_and_local_root`
- `tests/projectkoios/repository/base/test__RepositoryWorktree.py::test__RepositoryWorktree__allows_shared_repository_identity`
- `tests/projectkoios/repository/base/test__RepositoryWorktree.py::test__RepositoryWorktree__is_frozen_and_slotted`
- `tests/projectkoios/repository/base/test__RepositoryWorktree.py::test__RepositoryWorktree__has_canonical_and_compatibility_exports`

## Source mapping

- `src/python/projectkoios/repository/base.py`

## Navigation

- [Module `base`](../index.md)
- [Repository package](../../index.md)
