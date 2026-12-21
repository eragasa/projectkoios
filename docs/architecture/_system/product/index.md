<!-- Generated from specs/json/architecture/_system/product/index.json. -->

# Project Koios product architecture

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/_system/product/index.json`](../../../../specs/json/architecture/_system/product/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/_system/product/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.system.product`
- Architecture version: `0.3.0`
- Status: **Draft**
- Source SHA-256: `66bcf14fb6950235912b51c3120d4c1c50ad5590c1891ed134f9c3191edd7ced`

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

## Nuclear detector evidence laboratory routing

The accepted product-architecture route for PILOT-UC-04-01 assigns the local-only `projectkoios-nuclear` domain repository. Its documentation scaffold exists without a configured remote or implementation. This owner is justified because nuclear-specific synthetic detector identity and evidence specializations, declared defect fixtures, domain output and evaluation schemas, scientific limitations, and domain conformance are genuinely unowned. Remote repository creation, implementation, execution, and publication remain separately authorized work.

- `projectkoios-nuclear` owns only nuclear-domain synthetic detector and evidence specializations, synthetic read-only acquisition contracts, declared defect fixtures, domain output and evaluation schemas, explicit scientific limitations, and domain conformance.
- `projectkoios-physkit` retains reusable generic units, counting statistics, calibration mathematics, uncertainty, and visualization.
- `projectkoios-applications` retains cross-capability pilot composition, policy, recipes, and outcomes.
- References retains source and citation identity; Ingestion retains source ingestion, canonical evidence, and exact page projection; Search retains retrieval over admitted evidence; Workflow retains orchestration and runtime state; API and Web retain bounded interfaces.

Applications may depend on Nuclear and other reusable capability owners. Nuclear may depend on generic PhysKit and owner-defined evidence contracts. PhysKit and other generic owners must not import Nuclear, and Nuclear must not import Applications.

Nuclear does not own inference transport, hosted-provider selection, deployment, credentials or private storage, equipment control, regulated-source behavior, isotope, dose, safety, or compliance authority, or scientific acceptance. Inference-transport ownership and deployment ownership remain explicit blockers for inference and reference-deployment implementation.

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
