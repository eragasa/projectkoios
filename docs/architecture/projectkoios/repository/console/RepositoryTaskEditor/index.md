<!-- Generated from specs/json/architecture/projectkoios/repository/console/RepositoryTaskEditor/index.json. -->

# Class RepositoryTaskEditor

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/console/RepositoryTaskEditor/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/console/RepositoryTaskEditor/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/console/RepositoryTaskEditor/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.console.repository-task-editor`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `0eaa00157f4b80b25e034b95e1356ff2b51a177b2e66e9bf499287d6ee334046`

## Contract

RepositoryTaskEditor lists repository-owned Tasks JSON documents, validates unsaved source text against the configured schema and exact source-material evidence, projects valid candidates into SemanticTranscript, and atomically saves authoritative JSON with optimistic SHA-256 conflict detection. A successful save also regenerates the configured Tasks Markdown; validation failure does not mutate authority.

## Browser boundary

The TypeScript source mirror is the browser HTTP client for the same list, read, preview, and save operations. Browser content is rendered through DOM textContent and element construction rather than raw HTML injection.

## Navigation

- [Console package](../index.md)
- [Editor document](../RepositoryTaskEditorDocument/index.md)
- [Transcript composer](../RepositoryTaskTranscriptComposer/index.md)
