<!-- Generated from specs/json/architecture/projectkoios/docs/index.json. -->

# Subpackage projectkoios.docs

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/index.json`](../../../../specs/json/architecture/projectkoios/docs/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `98fc26120fa67d7c01222b26b730013bcfd08c97a4d8046fd913288bbcc7563a`

## Current responsibility

The subpackage owns a presentation-neutral semantic document algebra. projectkoios.docs.base supplies thin document and record foundations; projectkoios.docs.semantic supplies the closed SemanticDocument tree used by direct-authoring and upstream transcript or layout owners.

Semantic records preserve represented text, citations, source references, opaque math notation, proofs, lists, tables, diagrams, bibliography state, recursive sections, and canonical Task-owned records. They do not render Markdown, LaTeX, web, or PDF output and do not own extraction, layout, workflow, acceptance, or publication effects.

Document-family configuration, routing, and bounded JSON validation remain shared infrastructure. Renderer implementations remain in this distribution under projectkoios.docs.renderers and consume SemanticDocument values. Former rendering-coupled BaseDocument, component, Markdown, LaTeX, and TasksDocument surfaces remain deprecated compatibility APIs while consumers migrate; they are not semantic authorities for new code and are not removed by this migration.

## Dependency direction

```mermaid
flowchart TD
    B[docs.base] --> S[docs.semantic]
    T[tasks.records] --> S
    S --> R[External renderer owners]
    U[Transcript and authoring owners] --> S
    S -.- NO[No rendering extraction workflow or publication effects]
    L[Deprecated legacy docs] -. migration .-> S
```

## Compatibility policy

- Legacy rendering-coupled classes remain importable for bounded migration and expose inspectable `__deprecated__` metadata without flooding owner-internal rendering paths with warnings.
- New code constructs SemanticDocument and exact semantic component records.
- Schemas are generated from DataObject models by projectkoios.json_schema; docs does not own a duplicate generator.
- Candidate bibliography state, ResearchReport, extraction, layout, transcript workflow, and BibLaTeX rendering remain owner-local and outside this core algebra.

## Navigation

- [Document base](base/index.md)
- [Semantic document algebra](semantic/index.md)
- [Semantic document renderers](renderers/index.md)
- [Document-family configuration](configuration/index.md)
- [Strict JSON validation](validator/index.md)
- [Deprecated legacy document boundary](base/document/index.md)
- [Deprecated Markdown specializations](md/index.md)
- [Deprecated LaTeX specializations](latex/index.md)
- [Parent package](../index.md)

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_algebra.py` verifies exact public round trips, model-first schema validation, Task composition, owner transcript specialization, rendering separation, bibliography aggregation, and compatibility deprecation.
- `specs/json/docs/semantic-document/schema/v1/schema.json` and `specs/json/docs/semantic-transcript/schema/v1/schema.json` are deterministic generated Draft 2020-12 artifacts.
- Existing legacy document tests remain regression evidence for the deprecated migration surface.

## Source mapping

- `python/src/projectkoios/docs/base/`
- `python/src/projectkoios/docs/semantic/`
- `python/src/projectkoios/docs/renderers/`
- `python/src/projectkoios/docs/configuration.py`
- `python/src/projectkoios/docs/validator.py`
- `python/src/projectkoios/docs/md/`
- `python/src/projectkoios/docs/latex/`
