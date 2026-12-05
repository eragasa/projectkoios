<!-- Generated from specs/json/architecture/projectkoios/repository/base/Repository/index.json. -->

# Class Repository

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/base/Repository/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/base/Repository/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/base/Repository/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.base.repository`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `bd9d73a3cb6f35c12e82f9b6ebeb1fbf9546df7fbab74cf68f2e8025110ac89e`

## Current contract

`Repository` is a frozen, slotted Python `DataObjectModel` and a runtime-frozen TypeScript class representing one logical repository independently of a local checkout.

| Field | Type | Meaning |
| --- | --- | --- |
| `name` | `str` / `string` | Repository name supplied by the owning boundary. |
| `remote_url` / `remoteUrl` | `str \| None` / `string \| null` | Optional remote identity or location supplied by the owning boundary. |

The model contains no filesystem root. It does not validate a remote, choose a hosting provider, inspect Git state, infer a branch, or authorize a mutation. Provider- and Git-specific types may specialize this generic identity while retaining those responsibilities in their owning packages.

## Compatibility boundary

- `projectkoios.repository.Repository` is the canonical Python package export.
- `@projectkoios/tasks/repository/base` exports the canonical TypeScript `Repository` class.
- `projectkoios.repositories.models.Repository` is the same Python class object for compatibility.
- Bootstrap's `GitRepository` specializes this generic contract.

## Evidence

- `tests/projectkoios/repository/base/test__Repository.py` verifies field shape, path-free identity, immutability, slots, and canonical and compatibility exports.
- `tests/typescript/projectkoios/repository/base.test.ts` verifies supplied identity, path-free shape, and runtime freezing.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/repository/base.py`
- `src/typescript/projectkoios/repository/base.ts`
