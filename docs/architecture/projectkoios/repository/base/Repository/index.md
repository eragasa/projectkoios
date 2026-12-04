# Class `Repository`

## Contract

`Repository` is a frozen, slotted `DataObjectModel` representing one logical
repository independently of a local checkout.

| Field | Type | Meaning |
| --- | --- | --- |
| `name` | `str` | Repository name supplied by the owning boundary. |
| `remote_url` | `str \| None` | Optional remote identity or location supplied by the owning boundary. |

The model does not contain a filesystem root. It does not validate a remote,
choose a hosting provider, inspect Git state, infer a branch, or authorize a
mutation. Provider- and Git-specific types may specialize this generic identity
while retaining those responsibilities in their owning packages.

## Test evidence

- `tests/projectkoios/repository/base/test__Repository.py::test__Repository__defines_logical_identity_without_a_worktree`
- `tests/projectkoios/repository/base/test__Repository.py::test__Repository__is_frozen_and_slotted`
- `tests/projectkoios/repository/base/test__Repository.py::test__Repository__has_canonical_and_compatibility_exports`

## Source mapping

- `src/python/projectkoios/repository/base.py`

## Navigation

- [Module `base`](../index.md)
- [Repository package](../../index.md)
