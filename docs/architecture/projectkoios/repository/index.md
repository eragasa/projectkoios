<!-- Generated from specs/json/architecture/projectkoios/repository/index.json. -->

# Subpackage projectkoios.repository

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/index.json`](../../../../specs/json/architecture/projectkoios/repository/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `5a7f7bb75d6936640a43073239f51c9932690a139818692aa0f5ce52d002c1f8`

## Current responsibility

The subpackage owns canonical generic repository identity records. It separates one logical repository from any number of local worktrees without adding Git, hosting-provider, branch, task, mutation-policy, or filesystem-discovery state.

The Python package exports `Repository` and `RepositoryWorktree` from `projectkoios.repository.base`. The TypeScript source mirror is publicly consumable from the exact private-package subpath `@projectkoios/tasks/repository/base`; no serialization internals or broader repository framework are exported. The provisional plural Python package `projectkoios.repositories.models` re-exports the same class objects for existing consumers while retaining its separate `RepositoryFile` record.

## Cross-repository ownership

Project Koios owns these generic contracts. `projectkoios-bootstrap` depends on them and owns Git-specific `GitRepository` and `GitRepositoryWorktree` specializations. Moving or removing the generic contracts therefore requires an explicitly accepted replacement owner and coordinated dependency and import migration.

```mermaid
flowchart TD
    R[projectkoios.repository.Repository]
    W[projectkoios.repository.RepositoryWorktree]
    GR[projectkoios.bootstrap GitRepository]
    GW[projectkoios.bootstrap GitRepositoryWorktree]
    R --> DM[projectkoios.base.DataObjectModel]
    W --> DM
    W --> R
    GR --> R
    GW --> W
```

## Navigation

- [Generic repository identities](base/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/repository/__init__.py`
- `src/python/projectkoios/repository/base.py`
- `src/typescript/projectkoios/repository/base.ts`
- `src/python/projectkoios/repositories/models.py` compatibility re-exports

## Evidence mapping

- `tests/projectkoios/repository/base/test__Repository.py`
- `tests/projectkoios/repository/base/test__RepositoryWorktree.py`
- `tests/typescript/projectkoios/repository/base.test.ts`
- `projectkoios-bootstrap/python/src/projectkoios/bootstrap/integrations/git/repository/base.py`
- `projectkoios-bootstrap/python/src/projectkoios/bootstrap/integrations/git/worktree/base.py`
