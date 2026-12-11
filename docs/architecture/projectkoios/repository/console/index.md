<!-- Generated from specs/json/architecture/projectkoios/repository/console/index.json. -->

# Subpackage projectkoios.repository.console

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/console/index.json`](../../../../../specs/json/architecture/projectkoios/repository/console/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/console/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.console`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `58820af0f7472c87e6e2e618deb04bf8e348028351e321d9f49d21fd6970ef84`

## Current responsibility

The console subpackage performs explicit repository-local projections and trusted-environment editing for operator inspection. Its bounded Python and TypeScript transcript action validates one selected Tasks JSON source in a RepositoryWorktree and produces an immutable SemanticTranscript containing the canonical Task records and graph edges in source order. The editor adds schema-validated unsaved preview, rendered browser review, optimistic conflict detection, and coordinated JSON plus generated-Markdown saves.

The source Tasks file and its configured schema remain authoritative. Unsaved previews do not mutate the repository. Saves are explicit operator actions limited to the selected Tasks JSON source and its configured generated Markdown; the transcript remains diagnostic evidence and does not authorize execution, acceptance, publication, release, or deployment.

## Public contracts

- [`RepositoryTaskTranscriptRequest`](RepositoryTaskTranscriptRequest/index.md)
- [`RepositoryTaskTranscriptResult`](RepositoryTaskTranscriptResult/index.md)
- [`RepositoryTaskTranscriptComposer`](RepositoryTaskTranscriptComposer/index.md)
- [`RepositoryTaskEditorDocument`](RepositoryTaskEditorDocument/index.md)
- [`RepositoryTaskEditor`](RepositoryTaskEditor/index.md)

## Authority boundary

The Python composer and editor reuse DocumentFamilyConfiguration, TasksDocumentValidator, TasksDocumentRenderer, canonical records from projectkoios.tasks.records, and SemanticTranscript. The TypeScript modules provide the matching projection, browser client, and DOM review view through explicit private-package exports. The local HTTP boundary exposes only contained Tasks inventory, read, preview, save, and static module routes; it uses no authentication, token, provider, database, scheduler, workflow, publication, release, or deployment authority.

## Navigation

- [Schematic](schematic/index.md)
- [Implementation](implementation/index.md)
- [Repository package](../index.md)
