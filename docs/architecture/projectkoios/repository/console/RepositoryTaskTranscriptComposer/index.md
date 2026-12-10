<!-- Generated from specs/json/architecture/projectkoios/repository/console/RepositoryTaskTranscriptComposer/index.json. -->

# Class RepositoryTaskTranscriptComposer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/console/RepositoryTaskTranscriptComposer/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/console/RepositoryTaskTranscriptComposer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/console/RepositoryTaskTranscriptComposer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.console.repository-task-transcript-composer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `d890511945835a63cc981f489616eb0722292c17db479e210b380c8422f85242`

## Contract

The Python RepositoryTaskTranscriptComposer implements the generic DataObjectActionizer boundary. Its TypeScript source mirror exposes the same action name and equivalent deterministic composition through the existing TypeScript TasksDocumentValidator. Both validate one contained Tasks source and compose exact canonical Task records into an incomplete SemanticTranscript with whole-file provenance.

## Effects and authority

The action reads only the selected source, configured schemas, and source-material files required by TasksDocumentValidator. It performs no mutation, network access, scheduling, workflow execution, acceptance, publication, release, or deployment.

## Navigation

- [Console package](../index.md)
- [Request](../RepositoryTaskTranscriptRequest/index.md)
- [Result](../RepositoryTaskTranscriptResult/index.md)
