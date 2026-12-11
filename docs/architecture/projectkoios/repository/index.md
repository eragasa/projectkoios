<!-- Generated from specs/json/architecture/projectkoios/repository/index.json. -->

# Subpackage projectkoios.repository

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/index.json`](../../../../specs/json/architecture/projectkoios/repository/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `666eca9fc94fd4f8bd3092d51e3458c19cf13e7c9c7212a8c220630d5340e9fe`

## Current responsibility

The subpackage owns canonical generic repository identity records and the explicit immutable snapshot associating one repository worktree with already reconstructed Tasks documents. It separates one logical repository from any number of local worktrees without adding Git, hosting-provider, branch, mutation-policy, or filesystem-discovery state.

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
- [Repository worktree snapshot](worktree/index.md)
- [Repository console](console/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/repository/__init__.py`
- `python/src/projectkoios/repository/base.py`
- `typescript/src/projectkoios/repository/base.ts`
- `python/src/projectkoios/repository/worktree.py`
- `typescript/src/projectkoios/repository/worktree.ts`
- `python/src/projectkoios/repository/console/__init__.py`
- `python/src/projectkoios/repository/console/task_transcript.py`
- `typescript/src/projectkoios/repository/console/task_transcript.ts`
- `python/src/projectkoios/repository/console/projection.py`
- `typescript/src/projectkoios/repository/console/projection.ts`
- `python/src/projectkoios/repository/console/editor.py`
- `typescript/src/projectkoios/repository/console/editor.ts`
- `python/src/projectkoios/repositories/models.py` compatibility re-exports

## Evidence mapping

- `python/test/projectkoios/repository/base/test__Repository.py`
- `python/test/projectkoios/repository/base/test__RepositoryWorktree.py`
- `typescript/tests/projectkoios/repository/base.test.ts`
- `python/test/projectkoios/repository/worktree/test__RepositoryWorktreeSnapshot.py`
- `typescript/tests/projectkoios/repository/worktree.test.ts`
- `python/test/projectkoios/repository/console/test__RepositoryTaskTranscriptComposer.py`
- `python/test/projectkoios/repository/console/test__RepositoryTaskEditor.py`
- `typescript/tests/projectkoios/repository/console/task_transcript.test.ts`
- `typescript/tests/projectkoios/repository/console/editor.test.ts`
- `projectkoios-bootstrap/python/src/projectkoios/bootstrap/integrations/git/repository/base.py`
- `projectkoios-bootstrap/python/src/projectkoios/bootstrap/integrations/git/worktree/base.py`
