<!-- Generated from specs/json/architecture/projectkoios/repository/base/RepositoryWorktree/index.json. -->

# Class RepositoryWorktree

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/base/RepositoryWorktree/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/base/RepositoryWorktree/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/base/RepositoryWorktree/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.base.repository-worktree`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `bcc4e1a9a9fba0be67c7961dbf709f291fde32b104d8b3c5602ffc04c85cf09f`

## Current contract

`RepositoryWorktree` is a frozen, slotted `DataObjectModel` representing one local checkout of a logical `Repository`.

| Field | Type | Meaning |
| --- | --- | --- |
| `repository` | `Repository` | Composed logical repository identity. |
| `root` | `Path` | Local worktree root supplied by the owning boundary. |

The class composes `Repository`; it does not inherit from it. This preserves the one-to-many relationship in which distinct local roots can share one repository identity. The record retains the supplied `Path` exactly and performs no filesystem access, canonicalization, `.git` inspection, branch discovery, or permission inference.

## Compatibility boundary

- `projectkoios.repository.RepositoryWorktree` is the canonical package export.
- `projectkoios.repositories.models.RepositoryWorktree` is the same class object for compatibility.
- Bootstrap's `GitRepositoryWorktree` specializes this generic contract and separately owns Git behavior.

## Evidence

- `tests/projectkoios/repository/base/test__RepositoryWorktree.py` verifies composition, shared repository identity, exact local roots, immutability, slots, and canonical and compatibility exports.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/repository/base.py`
