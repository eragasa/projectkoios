<!-- Generated from specs/json/architecture/_system/product/index.json. -->

# Project Koios product architecture

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/_system/product/index.json`](../../../../specs/json/architecture/_system/product/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/_system/product/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.system.product`
- Architecture version: `0.4.1`
- Status: **Draft**
- Source SHA-256: `71f0d3417379b258a64352a5e3c0ba6561845c64f0600d6cf274f3ba4716c4bd`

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

## Power-domain evidence routing

The accepted product-architecture route assigns the local-only `projectkoios-power` domain repository and `projectkoios.power` namespace responsibility for reusable power-domain identities and synthetic evidence semantics. The owner covers bounded electrical-power systems from low-voltage DC through utility-scale generation and plant-level power evidence, including generation assets, configurations, measurements, events, performance, outage, maintenance-link, environmental-link, and review-evidence specializations. Individual contracts and implementations still require separately reviewed tasks. Remote repository creation, implementation, candidate adoption, execution, inference, deployment, publication, plant access, and equipment operation remain separately authorized work.

- `projectkoios-power` owns reusable power-domain synthetic identities and evidence specializations for sources, loads, storage, conversion, generation plants and trains, electrical networks, plant assets, configurations, meters, observations, events, performance, outages, maintenance links, environmental links, declared defects, bounded outputs and evaluations, scientific limitations, and domain conformance.
- For PILOT-UC-04-03 only, `projectkoios-power` temporarily holds authority for the bounded incubation of the combined-cycle scenario policy, evidence recipe, review-question candidates, and composition-candidate material needed by that pilot. Power commit `0ca4fbba2f7c9f21c873b6e39448512bf7672bf9` is the domain-contract, curriculum-research, and source baseline; it is not the authoritative incubation artifact. The next Power-owned output must create or adapt and commit an owner-local authoritative incubation artifact from the declared historical non-authoritative input. This bounded exception does not assign generic Applications ownership, workflow or runtime behavior, services, simulation, interfaces, deployment, or protected application outcomes to Power.
- `projectkoios-physkit` retains reusable generic physics and mathematics, including units and quantities, electrical and thermodynamic relations, heat balances, calibration and uncertainty mathematics, numerical integration, and generic visualization.
- `projectkoios-simulations` retains generic simulation abstractions, simulator-neutral configuration and result identity, and provider integrations.
- `projectkoios-applications` remains the generic owner for cross-capability applications, but it is not the current authority for the bounded PILOT-UC-04-03 incubation material and need not be created or modified for this pilot revision.
- References, Ingestion, and Search retain source and citation identity, canonical admitted evidence, immutable generic observation and derivation evidence, and retrieval over admitted evidence; Workflow, API, Web, inference, and deployment owners remain separate.

Generic Applications may compose Power with generic PhysKit, Simulations, and evidence contracts. During the bounded PILOT-UC-04-03 incubation, Power may document only the pilot-specific scenario policy, evidence recipe, review-question candidates, and composition candidates while depending narrowly on accepted generic PhysKit and evidence contracts and, only if separately accepted, referencing generic simulator identities. PhysKit, Simulations, and generic evidence owners must not import Power. Power must not import Applications, absorb generic Applications ownership, or acquire workflow/runtime, service, simulation, interface, deployment, protected-outcome, or human-authority responsibilities.

Power may define synthetic, read-only domain records about plant configuration, electrical and thermal-generation measurements, performance, events, outages, maintenance evidence, environmental evidence, scheduled or observed operating states, and declared limitations. It does not own simulator implementations, telemetry transports, SCADA or HMI products, PLC runtimes, workflow execution, API, Web, inference, deployment, credentials or private storage, equipment commands, operating procedures, switching or dispatch authority, protection action, electrical-safety authority, compliance disposition, operational authority, or scientific acceptance. PILOT-UC-04-02 remains a deterministic synthetic 12--24 V DC fixture exercise; PILOT-UC-04-03 is a separate documentation-only utility-generation research slice under the same Power owner.

The migration trigger for the PILOT-UC-04-03 incubation is a concrete proposal for an accepted destination owner after a Power-owned authoritative incubation artifact has been committed. The gate includes the exact artifact revision, a complete inventory of the pilot-specific material, provenance-preserving transfer and compatibility rules, dependency review, and acceptance by the materially affected owners. Satisfying that gate makes migration eligible but does not transfer authority. Authority moves from Power only through a separately accepted Project Koios architecture revision that names the destination, effective revision, transferred scope, and remaining Power responsibilities.

Candidate open-source simulation and presentation components may be documented for later exact-version, license, security, dependency, and read-only-role review, but the architecture slice adopts, installs, executes, pins, or integrates none of them. Project Koios observes and exports bounded evidence; it does not build a SCADA stack or create a command path.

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
