<!-- Generated from specs/json/architecture/projectkoios/index.json. -->

# Package projectkoios

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/index.json`](../../../specs/json/architecture/projectkoios/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `5ae519a94590dd56624b5a45ddcf7458159d22e40e6a032a1a7adbcc6730c12e`

## Current responsibility

The package currently owns the thin struct-like DataObject and function-like Actionizer hierarchy, deterministic model-first JSON Schema generation for DataObjectModel dataclasses, explicit repository validators for Python test ownership names, generic repository and worktree identity records, and the Python foundation used by the configured Architecture, Policy, and Tasks document families: strict reversible serialization; shared family configuration, bounded JSON validation, code blocks, and diagrams; and family-specific validation and deterministic one-way Markdown rendering. These records and tools retain exact supplied identity or authoritative source evidence.

The package does not grant document acceptance, publication, task authorization, scheduling, dispatch, or execution authority. The current root architecture is limited to the JSON-authoritative `projectkoios.base`, `projectkoios.json_schema`, `projectkoios.validation`, `projectkoios.repository`, `projectkoios.serialization`, `projectkoios.docs`, `projectkoios.architecture`, `projectkoios.policy`, and `projectkoios.tasks` subtrees.

## Dependency direction

```mermaid
flowchart TD
    REPO[projectkoios.repository identity]
    BASE[projectkoios.base.DataObjectModel]
    SCHEMA[projectkoios.json_schema]
    VALIDATORS[projectkoios.validation]
    SER[projectkoios.serialization]
    DOCS[projectkoios.docs shared infrastructure]
    ARCH[projectkoios.architecture.docs tooling]
    POLICY[projectkoios.policy.docs tooling]
    TASKS[projectkoios.tasks.docs tooling]

    REPO --> BASE
    SCHEMA --> BASE
    VALIDATORS --> BASE
    SER --> BASE
    DOCS --> BASE
    DOCS --> SER
    ARCH --> DOCS
    POLICY --> BASE
    POLICY --> DOCS
    POLICY --> SER
    TASKS --> BASE
    TASKS --> DOCS
    TASKS --> SER
```

Arrows mean imports or depends on. The thin BaseObject hierarchy is the shared structural and functional classification boundary. Model-first schema generation depends only on that boundary and standard dataclass/type metadata; it does not add schema behavior to DataObjectModel. Repository validators use explicit requests and immutable diagnostics rather than ambient test discovery. Repository identities depend only on `DataObjectModel` and remain independent of document tooling. Serialization is the generic representation base. Shared document infrastructure owns the universal BaseDocument and DocumentSection hierarchy, semantic document components, Markdown and LaTeX specializations, family routing, strict JSON validation, and reusable code and Mermaid diagram values. Architecture, Policy, and Tasks tooling are sibling consumers; no family-specific package depends on another family-specific package.

## Authoritative architecture boundaries

| Boundary | Current ownership |
| --- | --- |
| `projectkoios.base` | Exact thin DataObject, immutable model, action request/result, and generic function-like Actionizer hierarchy; BaseObject remains an architecture classification rather than a Python class. |
| `projectkoios.json_schema` | Deterministic Draft 2020-12 generation requests, results, and actionizer for closed DataObjectModel dataclass schemas; checked-in artifacts remain domain-owned. |
| `projectkoios.validation` | Explicit deterministic repository checks, currently including Python test filename and sole-owner-class validation for caller-supplied paths. |
| `projectkoios.repository` | Canonical generic repository identity and composed local-worktree records, including compatibility exports consumed by Bootstrap specializations. |
| `projectkoios.serialization` | Canonical typed JSON, typed records, exact string-wire enums, immutable lists, and immutable tables. |
| `projectkoios.docs` | Universal document and section boundaries, optional semantic components, Markdown and LaTeX specializations, configured family routing, bounded strict JSON validation, code blocks, and diagram values. |
| `projectkoios.architecture.docs` | Architecture source validation and deterministic Markdown rendering through the shared document layer. |
| `projectkoios.policy.docs` | Leaf policy models, the recursive all-policies hierarchy, strict validation, and deterministic Markdown rendering. |
| `projectkoios.tasks.docs` | Immutable development-task records, asserted graph/source validation, and deterministic non-executable Markdown rendering. |

## Tasks tooling boundary

`projectkoios.tasks.docs` is implemented tooling architecture. It owns semantic task records, source and graph validation, and rendering. Files under `specs/json/tasks/` are task instances governed by that tooling; they describe work and are not architecture authority.

Tasks tooling does not infer execution order, schedule or dispatch work, authorize side effects, or implement CPN runtime semantics. Architecture sources render beneath `docs/architecture`; task instances render separately beneath `docs/tasks`.

## External References, Ingestion, and Search boundary

References at the root, Ingestion under `packages/ingestion`, and Search under `packages/search` share `github.com/eragasa/projectkoios-references` and one repository lock while retaining separate distributions. That capability workspace remains outside this core Python foundation.

References owns source and citation identity. Ingestion supplies canonical source evidence and exact page projection. Search owns chunks, including deterministic page-projection chunk derivation, indexing, ranking, and retrieval. Search may depend narrowly on an exact Ingestion leaf contract; Ingestion does not import Search.

Chunking is not a standalone `projectkoios.chunking` package in this repository. `projectkoios.search.page_projection_chunking` is implemented under `packages/search` in the shared capability repository. The obsolete local line-chunking prototype and `dev/rag_mvp` spike, their tests, and their manual Architecture pages remain removed rather than becoming parallel core implementations.

## Navigation

- [Base-object hierarchy](base/index.md)
- [Model-first JSON Schema generation](json_schema/index.md)
- [Repository validation](validation/index.md)
- [Repository identity](repository/index.md)
- [Serialization](serialization/index.md)
- [Shared structured-document infrastructure](docs/index.md)
- [Architecture document tooling](architecture/index.md)
- [Policy documents](policy/index.md)
- [Tasks tooling](tasks/index.md)

## Source mapping

- `python/src/projectkoios/base.py`
- `python/src/projectkoios/json_schema/`
- `python/src/projectkoios/validation/`
- `python/src/projectkoios/repository/`
- `python/src/projectkoios/repositories/models.py` compatibility exports
- `python/src/projectkoios/serialization/`
- `python/src/projectkoios/docs/base/document.py`
- `python/src/projectkoios/docs/section.py`
- `python/src/projectkoios/docs/` semantic components and format specializations
- `python/src/projectkoios/docs/configuration.py`
- `python/src/projectkoios/docs/validator.py`
- `python/src/projectkoios/docs/code.py`
- `python/src/projectkoios/docs/diagrams.py`
- `python/src/projectkoios/architecture/docs/`
- `python/src/projectkoios/policy/docs/`
- `python/src/projectkoios/tasks/docs/`
- `specs/json/document-families/configuration.json`

## Evidence mapping

- `python/test/projectkoios/base/`
- `python/test/projectkoios/json_schema/`
- `python/test/projectkoios/validation/`
- `python/test/projectkoios/repository/base/`
- `python/test/projectkoios/serialization/`
- `python/test/projectkoios/docs/test__BaseDocument.py`
- `python/test/projectkoios/docs/test__DocumentSection.py`
- `python/test/projectkoios/docs/` semantic component tests
- `python/test/projectkoios/docs/test__DocumentFamilyConfiguration.py`
- `python/test/projectkoios/docs/test__JsonDocumentValidator.py`
- `python/test/projectkoios/docs/test__CodeBlock.py`
- `python/test/projectkoios/docs/test__Diagram.py`
- `python/test/projectkoios/architecture/docs/test__ArchitectureDocumentRenderer.py`
- `python/test/projectkoios/policy/docs/`
- `python/test/projectkoios/tasks/docs/`
