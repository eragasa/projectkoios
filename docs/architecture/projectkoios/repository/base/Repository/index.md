<!-- Generated from specs/json/architecture/projectkoios/repository/base/Repository/index.json. -->

# Class Repository

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/base/Repository/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/base/Repository/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/base/Repository/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.base.repository`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9692ae827775c3089a758c6c91fcf1a3c9b11789e4f15e7098c31541dcd449b7`

## Current contract

`Repository` is a frozen, slotted `DataObjectModel` representing one logical repository independently of a local checkout.

| Field | Type | Meaning |
| --- | --- | --- |
| `name` | `str` | Repository name supplied by the owning boundary. |
| `remote_url` | `str \| None` | Optional remote identity or location supplied by the owning boundary. |

The model contains no filesystem root. It does not validate a remote, choose a hosting provider, inspect Git state, infer a branch, or authorize a mutation. Provider- and Git-specific types may specialize this generic identity while retaining those responsibilities in their owning packages.

## Compatibility boundary

- `projectkoios.repository.Repository` is the canonical package export.
- `projectkoios.repositories.models.Repository` is the same class object for compatibility.
- Bootstrap's `GitRepository` specializes this generic contract.

## Evidence

- `tests/projectkoios/repository/base/test__Repository.py` verifies field shape, path-free identity, immutability, slots, and canonical and compatibility exports.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/repository/base.py`
