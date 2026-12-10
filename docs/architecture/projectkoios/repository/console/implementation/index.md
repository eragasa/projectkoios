<!-- Generated from specs/json/architecture/projectkoios/repository/console/implementation/index.json. -->

# Repository console implementation

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/console/implementation/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/console/implementation/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/console/implementation/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.console.implementation`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9439e4496d192580af843592f1c351f8224efe3829e0d7df065d4d63e3bc5f73`

## Contained source selection

RepositoryTaskTranscriptRequest accepts an exact RepositoryWorktree and a relative PurePosixPath beneath specs/json/tasks. Absolute paths, parent traversal, schema files, non-JSON inputs, symlinks, missing files, and resolved paths outside the worktree fail closed.

## Validation and composition

The composer loads the repository's configured document families through JsonDocumentValidator and selects the canonical Tasks family. TasksDocumentValidator then checks the exact source bytes, schema, canonical record invariants, graph relationships, and every declared source-material digest before composition.

The deprecated TasksDocumentIndex is retained only at the validated input boundary. The composer does not reuse its legacy presentation sections. Instead it places exact TaskSourceMaterial, DevelopmentTask, TaskDecompositionEdge, and TaskDependencyEdge values into new semantic DocumentSection values.

## Transcript identity and limitations

The source identity is content-addressed from the exact Tasks JSON bytes. The transcript identity is deterministically derived from the projection version, source identity, and canonical task document identity. Ordered provenance currently uses one whole-file span. The result is incomplete by contract and declares that it grants no execution, acceptance, publication, or release authority.

## Verification

- Python source: `python/src/projectkoios/repository/console/task_transcript.py`
- TypeScript source mirror: `typescript/src/projectkoios/repository/console/task_transcript.ts`
- Python tests: `python/test/projectkoios/repository/console/test__RepositoryTaskTranscriptComposer.py`
- TypeScript tests: `typescript/tests/projectkoios/repository/console/task_transcript.test.ts`
- Pilot source: `specs/json/tasks/semantic-documents.json`

## Navigation

- [Package index](../index.md)
- [Schematic](../schematic/index.md)
