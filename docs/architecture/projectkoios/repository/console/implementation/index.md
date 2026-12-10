<!-- Generated from specs/json/architecture/projectkoios/repository/console/implementation/index.json. -->

# Repository console implementation

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/console/implementation/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/console/implementation/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/console/implementation/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.console.implementation`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `af1a2db00d593959585aa03fe07b974ba1514f82e79abb32ed29e749f4df0db6`

## Contained source selection

RepositoryTaskTranscriptRequest accepts an exact RepositoryWorktree and a relative PurePosixPath beneath specs/json/tasks. Absolute paths, parent traversal, schema files, non-JSON inputs, symlinks, missing files, and resolved paths outside the worktree fail closed.

## Validation and composition

The composer loads the repository's configured document families through JsonDocumentValidator and selects the canonical Tasks family. TasksDocumentValidator then checks the exact source bytes, schema, canonical record invariants, graph relationships, and every declared source-material digest before composition.

The deprecated TasksDocumentIndex is retained only at the validated input boundary. The composer does not reuse its legacy presentation sections. Instead it places exact TaskSourceMaterial, DevelopmentTask, TaskDecompositionEdge, and TaskDependencyEdge values into new semantic DocumentSection values.

## Editor validation and save

RepositoryTaskEditor accepts unsaved UTF-8 text without first modifying authority. It performs bounded duplicate-member-safe JSON parsing, configured Draft 2020-12 schema validation, canonical TasksDocumentIndex reconstruction, graph validation, and exact source-material byte-count and SHA-256 checks before composing a preview transcript.

Save requires the SHA-256 observed when the source was opened. A current valid candidate is written through a same-directory temporary file and atomic replace, then passed through TasksDocumentRenderer so the configured Markdown remains current. Validation and conflict failures do not mutate the source.

## Trusted browser boundary

The standard-library HTTP boundary serves one repository root chosen by the operator. It provides contained inventory, read, preview, save, and static console resources; host and port are command-line configurable. Responses are no-store, nosniff, and restricted by same-origin script and style Content Security Policy directives. The DOM view uses textContent and element construction rather than raw HTML injection.

## Transcript identity and limitations

The source identity is content-addressed from the exact Tasks JSON bytes. The transcript identity is deterministically derived from the projection version, source identity, and canonical task document identity. Ordered provenance currently uses one whole-file span. The result is incomplete by contract and declares that it grants no execution, acceptance, publication, or release authority.

## Verification

- Python sources: `python/src/projectkoios/repository/console/{projection,task_transcript,editor}.py`
- TypeScript sources: `typescript/src/projectkoios/repository/console/{projection,task_transcript,editor}.ts`
- Python tests: `python/test/projectkoios/repository/console/test__RepositoryTaskTranscriptComposer.py` and `test__RepositoryTaskEditor.py`
- TypeScript tests: `typescript/tests/projectkoios/repository/console/task_transcript.test.ts` and `editor.test.ts`
- Console entry point: `projectkoios-repository-console`
- Pilot source: `specs/json/tasks/semantic-documents.json`

## Navigation

- [Package index](../index.md)
- [Schematic](../schematic/index.md)
