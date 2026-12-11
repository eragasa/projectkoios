<!-- Generated from specs/json/architecture/projectkoios/repository/console/schematic/index.json. -->

# Repository console schematic

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/repository/console/schematic/index.json`](../../../../../../specs/json/architecture/projectkoios/repository/console/schematic/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/repository/console/schematic/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.repository.console.schematic`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `c7ec3f799258064e366942790cb7ed8e86f53140e17ff1156b514b21a669f2b1`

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

## Editor flow

```mermaid
flowchart LR
    B[Browser DOM editor]
    H[Trusted local HTTP boundary]
    E[RepositoryTaskEditor]
    J[Authoritative Tasks JSON]
    V[Configured validation]
    S[SemanticTranscript preview]
    M[Generated Tasks Markdown]
    B -->|read or preview| H
    H --> E
    E --> V
    V --> S
    S --> H
    H --> B
    B -->|explicit save plus expected SHA-256| H
    H --> E
    E --> J
    E --> M
```

Browser content is constructed with DOM text nodes rather than raw HTML injection. The boundary serves no-store responses with nosniff and a same-origin Content Security Policy. Host and port are operator-configurable for the trusted environment.

## Navigation

- [Package index](../index.md)
- [Implementation](../implementation/index.md)
