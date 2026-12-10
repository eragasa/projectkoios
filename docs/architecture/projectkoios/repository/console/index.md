<!-- Generated from specs/json/architecture/projectkoios/repository/console/index.json. -->

# Subpackage projectkoios.repository.console

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/console/index.json`](../../../../../specs/json/architecture/projectkoios/repository/console/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/console/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.console`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `3cbef60e7011cca1c5216d36e71428551393be923fed7cb1e038ab78c3b0be7c`

## Current responsibility

The console subpackage performs explicit repository-local projections for operator inspection. Its first bounded Python and TypeScript action validates one selected Tasks JSON source in a RepositoryWorktree and produces an immutable SemanticTranscript containing the canonical Task records and graph edges in source order.

The source Tasks file and its configured schema remain authoritative. The transcript is diagnostic evidence and does not authorize execution, acceptance, publication, release, or mutation of the source repository.

## Public contracts

- [`RepositoryTaskTranscriptRequest`](RepositoryTaskTranscriptRequest/index.md)
- [`RepositoryTaskTranscriptResult`](RepositoryTaskTranscriptResult/index.md)
- [`RepositoryTaskTranscriptComposer`](RepositoryTaskTranscriptComposer/index.md)

## Authority boundary

The Python composer reuses DocumentFamilyConfiguration, TasksDocumentValidator, canonical records from projectkoios.tasks.records, the generic DataObject action boundary, and SemanticTranscript. The TypeScript source mirror reuses its existing TasksDocumentValidator and runtime-frozen canonical records and is exported from `@projectkoios/tasks/repository/console/task-transcript`. Neither implementation defines another Task model, transcript model, schema, workflow, scheduler, provider, or persistence authority.

## Navigation

- [Schematic](schematic/index.md)
- [Implementation](implementation/index.md)
- [Repository package](../index.md)
