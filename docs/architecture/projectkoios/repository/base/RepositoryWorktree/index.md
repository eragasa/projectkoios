<!-- Generated from specs/json/architecture/projectkoios/repository/base/RepositoryWorktree/index.json. -->

# Class RepositoryWorktree

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/base/RepositoryWorktree/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/base/RepositoryWorktree/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/base/RepositoryWorktree/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.base.repository-worktree`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `92a918dd019474a2a535386aabbcbed9e560fa109aa57ead37eb612b492604a8`

## Current contract

`RepositoryWorktree` is a frozen, slotted Python `DataObjectModel` and a runtime-frozen TypeScript class representing one local checkout of a logical `Repository`.

| Field | Type | Meaning |
| --- | --- | --- |
| `repository` | `Repository` | Composed logical repository identity. |
| `root` | `Path` / `string` | Local worktree root supplied by the owning boundary. |

The class composes `Repository`; it does not inherit from it. This preserves the one-to-many relationship in which distinct local roots can share one repository identity. Python retains the supplied `Path` exactly; TypeScript retains the supplied path string exactly. Neither implementation performs filesystem access, canonicalization, `.git` inspection, branch discovery, or permission inference.

## Compatibility boundary

- `projectkoios.repository.RepositoryWorktree` is the canonical Python package export.
- `@projectkoios/tasks/repository/base` exports the canonical TypeScript `RepositoryWorktree` class.
- `projectkoios.repositories.models.RepositoryWorktree` is the same Python class object for compatibility.
- Bootstrap's `GitRepositoryWorktree` specializes this generic contract and separately owns Git behavior.

## Evidence

- `python/test/projectkoios/repository/base/test__RepositoryWorktree.py` verifies composition, shared repository identity, exact local roots, immutability, slots, and canonical and compatibility exports.
- `tests/typescript/projectkoios/repository/base.test.ts` verifies composition, shared identity, exact path-string retention, and runtime freezing.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/repository/base.py`
- `src/typescript/projectkoios/repository/base.ts`
