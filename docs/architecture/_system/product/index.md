<!-- Generated from specs/json/architecture/_system/product/index.json. -->

# Project Koios product architecture

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/_system/product/index.json`](../../../../specs/json/architecture/_system/product/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/_system/product/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.system.product`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `fef9f88f65d34e86d9c0d30597370e90563910c3af24d6213a846b47b8e11b2b`

## Current product architecture

Project Koios is a multi-repository system. This repository owns product and cross-repository architecture. Capability repositories own their implementation architecture. Repository routing is maintained by `projectkoios-bootstrap/maps/repositories.md`.

The local Python package is limited to shared foundations and JSON-authoritative Architecture, Policy, and Tasks document tooling. It does not contain Search, chunking, Ingestion, API, References, Workflow, or application implementations.

## Ingestion and Search

`projectkoios-ingestion` owns source ingestion, canonical evidence, and exact page projection. `projectkoios-search` owns deterministic chunk derivation, indexing, ranking, and retrieval. Search may consume an exact owner-defined Ingestion leaf contract through a narrow dependency; Ingestion does not import Search.

Chunking is not a standalone package in this repository. The current page-projection chunking implementation belongs to `projectkoios.search.page_projection_chunking` in `projectkoios-search`.

## Evidence-grounded long-form authoring

Long-form authoring composes owner-defined References, Ingestion, Search, Applications, Workflow, API, and Web capabilities without transferring their contracts into this repository. References owns source and citation identity. Ingestion owns canonical source evidence. Search owns retrieval evidence. Applications owns cross-capability composition. Workflow owns execution state and replay. API and Web expose bounded interfaces.

Retrieved evidence, generated text, and automated assessments do not establish scientific validity, publication acceptance, or human approval.

## Planned architecture

Planned capability work is implemented only in its assigned owner repository. A plan or use case does not authorize local duplicate implementations, new repository ownership, scheduling, execution, release, or publication.

- Use cases define product outcomes.
- Architecture defines ownership and dependency boundaries.
- Tasks describe non-executable development work.
- Workflow owns runtime orchestration and state.
- Human review remains authoritative for acceptance decisions.

## Navigation

- [Project Koios Python foundations](../../projectkoios/index.md)
- [Use-case catalog](../../../use-cases/README.md)
- [Contract catalog](../../../contracts/README.md)
