<!-- Generated from specs/json/architecture/projectkoios/repository/console/RepositoryTaskEditorDocument/index.json. -->

# Class RepositoryTaskEditorDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/console/RepositoryTaskEditorDocument/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/console/RepositoryTaskEditorDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/console/RepositoryTaskEditorDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.console.repository-task-editor-document`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `2196b6e552c8a3b28923147e65462ba16b4578449c733c201eb204df43ec5417`

## Contract

RepositoryTaskEditorDocument binds one contained Tasks source path, exact UTF-8 source text, lowercase source SHA-256, and its diagnostic SemanticTranscript. Python retains the nominal transcript object; the browser client retains the corresponding JSON mapping received from the local console boundary.

## Authority

This value is a review snapshot. It does not replace the repository-owned JSON source, grant Task acceptance, or authorize workflow, publication, release, or deployment effects.

## Navigation

- [Console package](../index.md)
- [Editor](../RepositoryTaskEditor/index.md)
