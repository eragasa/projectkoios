<!-- Generated from specs/json/architecture/_system/product/index.json. -->

# Project Koios product architecture

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/_system/product/index.json`](../../../../specs/json/architecture/_system/product/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/_system/product/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.system.product`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `fecf9143525adb476b929c1c6c08a44cffc299482416ec1bea7817cf80dfab91`

## Current product architecture

Project Koios is a multi-repository system. This repository owns product and cross-repository architecture. Capability repositories own their implementation architecture. Repository routing is maintained by `projectkoios-bootstrap/maps/repositories.md`.

The local Python package is limited to shared foundations and JSON-authoritative Architecture, Policy, and Tasks document tooling. It does not contain Search, chunking, Ingestion, API, References, Workflow, or application implementations.

## References, Ingestion, and Search

References, Ingestion, and Search share the source repository `github.com/eragasa/projectkoios-references` on its default `main` branch. References occupies the repository root, Ingestion is implemented under `packages/ingestion`, and Search is implemented under `packages/search`. They share one repository lock while retaining separate distributions and capability ownership. The core Python foundation remains outside that capability repository.

References owns source and citation identity. Ingestion owns source ingestion, canonical evidence, and exact page projection. Search owns deterministic chunk derivation, indexing, ranking, and retrieval. Search may consume an exact owner-defined Ingestion leaf contract through a narrow dependency; Ingestion does not import Search.

Chunking is not a standalone package in this repository. The current page-projection chunking implementation belongs to `projectkoios.search.page_projection_chunking` under `packages/search` in the shared capability repository.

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
