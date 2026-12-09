<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/renderer/TasksDocumentRenderer/index.json. -->

# Class TasksDocumentRenderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/renderer/TasksDocumentRenderer/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/renderer/TasksDocumentRenderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/renderer/TasksDocumentRenderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.renderer.tasks-document-renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `a8c23c7a9616e64f808be39689b603216f0b242b2538408f1dd46b16ef90a95d`

## Current responsibility

`TasksDocumentRenderer` validates one configured Tasks source, delegates purpose, identity semantics, source evidence, task fields, decomposition, and dependencies to `TasksDocumentIndex.to_md()`, and adds generated-file provenance plus SHA-256 of exact authoritative source bytes.

## Rendering boundary

- The authoritative JSON path, exact source hash, and standard command are visible.
- The document-owned semantic view preserves source order only for presentation.
- The renderer derives no task identity, graph relationship, progress, execution order, or authority.
- Output must remain beneath `docs/tasks`.
- `write()` creates parents and writes exact bytes; `check()` accepts only a regular non-symlinked byte-identical output.
- Markdown is never reconstructed into task JSON.

## Evidence

- `python/test/projectkoios/tasks/docs/test__TasksDocumentRenderer.py` verifies every configured Tasks source has its exact generated mirror.
- `python/test/projectkoios/tasks/docs/test__TasksDocumentIndex.py` covers the semantic Markdown and LaTeX delegated by this renderer.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/tasks/docs/renderer.py`
