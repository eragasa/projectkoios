<!-- Generated from specs/json/architecture/projectkoios/repository/console/schematic/index.json. -->

# Repository console schematic

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/console/schematic/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/console/schematic/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/console/schematic/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.console.schematic`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `44ce8ef6add1ac4e82ef795aa569097e6e4fba1a281c1c4e6687055d08e093ad`

## Projection flow

```mermaid
flowchart TD
    R[RepositoryTaskTranscriptRequest]
    W[RepositoryWorktree]
    C[DocumentFamilyConfiguration]
    V[TasksDocumentValidator]
    T[Canonical Task records]
    P[RepositoryTaskTranscriptComposer]
    S[SemanticTranscript]
    O[RepositoryTaskTranscriptResult]
    R --> W
    R --> P
    P --> C
    P --> V
    V --> T
    T --> P
    P --> S
    S --> O
```

One whole-file SourceReference correlates the source content digest and repository-relative path with every projected section. The explicit incomplete status and limitations prevent the diagnostic transcript from being mistaken for an accepted final document.

## Navigation

- [Package index](../index.md)
- [Implementation](../implementation/index.md)
