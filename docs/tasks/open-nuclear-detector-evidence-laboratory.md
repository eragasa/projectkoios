<!-- Generated from specs/json/tasks/open-nuclear-detector-evidence-laboratory.json. -->

# Prepare the open nuclear detector evidence laboratory pilot

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/open-nuclear-detector-evidence-laboratory.json`](../../specs/json/tasks/open-nuclear-detector-evidence-laboratory.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/open-nuclear-detector-evidence-laboratory.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.open-nuclear-detector-evidence-laboratory`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `6adc023dfbf282006e7ee089b31864fd53bf6cf3399037c84272b8a31b0d1379`

## Purpose

Define the owner routing, synthetic measurement contracts, evidence-gated inference boundary, and reference deployment needed to make PILOT-UC-04-01 implementation-ready without authorizing regulated sources, instrument operation, inference, or deployment.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.open-nuclear-detector-evidence-laboratory#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `instrumented-assurance-use-case` | docs/use-cases/uc-04.evidence-grounded-instrumented-assurance.md | `c8435342b78b42c55e4df324c7b55f1ea6c16cbe4b93df191c1950f811ac195b` | 16489 |
| `nuclear-detector-pilot` | docs/pilots/pilot-uc-04.open-nuclear-detector-evidence-laboratory.md | `8e0a8359d1b0c05123734d2fb0b340467970deb2b679860bed935d45170dd4f8` | 15164 |

## Tasks

### `prepare-nuclear-detector-pilot` — Prepare the synthetic nuclear detector evidence pilot

Produce a reviewed implementation boundary and readiness record for a synthetic-only detector evidence cycle that preserves source, instrument, observation, derivation, AI, and human-review distinctions.

- Value: `evidence-grounded-instrumentation`
- Estimated size: `large`
- Requirements bindings: `instrumented-assurance-use-case` (Cross-domain instrumented-assurance requirements), `nuclear-detector-pilot` (Synthetic nuclear detector pilot boundary)

#### Inputs

- UC-04 instrumented-assurance outcome.
- PILOT-UC-04-01 synthetic nuclear detector boundary.

#### Outputs

- Reviewed owner and contract routing.
- Synthetic fixture and reference-deployment plan.
- Pilot readiness and blocker record.

#### Changes

- Coordinate the bounded planning tasks without implementing duplicate capability ownership in the mothership repository.

#### Acceptance

- Every executable or effectful responsibility has an accepted owner or remains an explicit blocker.
- The first pilot revision uses synthetic pulses or explicitly approved public spectra only.
- The plan contains no reactor, dose, safety, isotope-authority, compliance, equipment-control, or regulated-source behavior.
- Execution remains separately authorized after readiness review.

#### Non-goals

- Operate a detector or regulated source.
- Create a new repository before owner review.
- Implement capability contracts in the mothership repository.
- Authorize inference or deployment.

### `select-pilot-owners` — Select pilot capability and deployment owners

Resolve ownership for instrument acquisition, measurement evidence, scientific models, cross-capability composition, inference transport, deployment, and human review before implementation begins.

- Value: `architecture-clarity`
- Estimated size: `medium`
- Requirements bindings: `nuclear-detector-pilot` (Participating-owner candidates and exclusions)

#### Inputs

- Current Project Koios product and application architecture.
- Candidate owners listed by PILOT-UC-04-01.

#### Outputs

- Reviewed owner-routing record.
- Explicit owner acceptance, rejection, or blocker for each responsibility.

#### Changes

- Map each responsibility to an existing owner when its architecture permits it.
- Identify any genuinely unowned capability without creating a repository or compatibility facade.
- Record dependency direction and prohibited imports.

#### Acceptance

- The mothership retains product architecture and does not absorb instrument, inference, or application implementations.
- Instrument observation remains separate from equipment control.
- Scientific review and radiation-safety authority remain external human roles.
- Unaccepted ownership blocks implementation rather than being inferred.

#### Non-goals

- Create source modules or packages.
- Treat a use case or pilot record as owner acceptance.
- Assign protected scientific or radiation-safety authority to software.

### `define-synthetic-measurement-contracts` — Define synthetic detector measurement and evidence contracts

Specify the smallest owner-defined contracts for deterministic synthetic pulses or spectra, instrument identity, calibration, immutable observations, derivations, uncertainty, and injected defects.

- Value: `measurement-provenance`
- Estimated size: `large`
- Requirements bindings: `instrumented-assurance-use-case` (Instrument, observation, derivation, and evidence requirements), `nuclear-detector-pilot` (Synthetic detector fixture and defect boundary)

#### Inputs

- Synthetic-only pilot scope.
- Accepted owner-routing record.
- Existing PhysKit, Ingestion, References, Search, and Workflow contracts.

#### Outputs

- Contract proposals owned by the selected repositories.
- Synthetic fixtures and conformance-test plan.
- Explicit scientific limitations.

#### Changes

- Define stable synthetic instrument and configuration identity.
- Define raw pulse or spectrum observation identity without silent correction.
- Define calibration and deterministic derivation relationships.
- Define at least one missing, conflicting, or invalid evidence fixture.
- Define offline evidence-package verification.

#### Acceptance

- Synthetic inputs are deterministic and contain no protected or regulated-source data.
- Raw observations remain distinct from derived spectra, candidate labels, and reviewed conclusions.
- Units, uncertainty assumptions, exclusions, software revisions, and parameters are explicit.
- No contract grants isotope, dose, safety, compliance, or operational authority.

#### Non-goals

- Model a reactor or nuclear plant.
- Qualify a detector for operational use.
- Implement medical, safeguards, security, dosimetry, or health-physics behavior.
- Acquire a regulated source.

### `define-evidence-gated-inference` — Define the evidence-gated nuclear teaching inference boundary

Specify a provider-neutral inference contract that accepts only bounded admitted evidence, has no web-search capability, returns strict non-authoritative output, and retains exact receipts.

- Value: `bounded-ai-assistance`
- Estimated size: `medium`
- Requirements bindings: `instrumented-assurance-use-case` (Evidence-gated AI and human-review requirements), `nuclear-detector-pilot` (Nuclear teaching inference exclusions and receipts)

#### Inputs

- Admitted method, calibration, observation, and derivation evidence.
- Selected inference transport owner.
- Synthetic unsupported-claim and prompt-injection fixtures.

#### Outputs

- Task-specific request and response schema proposal.
- Model, runtime, evidence-limit, no-egress, and receipt requirements.
- Synthetic inference evaluation plan.

#### Changes

- Define allowed summarization, evidence-gap, candidate-explanation, and review-question purposes.
- Require exact evidence identifiers and locators for retained claims.
- Require explicit insufficient-evidence and conflicting-evidence behavior.
- Define cancellation, timeout, retention, and offline-degradation behavior.

#### Acceptance

- The model cannot invoke web search or treat pretrained memory as retained evidence.
- Unsupported citations and protected nuclear dispositions fail closed.
- Output remains automated and unreviewed until an append-only human decision.
- Inference unavailability does not block deterministic acquisition, analysis, review, or export.

#### Non-goals

- Authorize a hosted provider or transmit private data.
- Identify isotopes authoritatively.
- Determine dose, safety, compliance, or operational significance.
- Train a model on student, customer, or protected evidence.

### `define-reference-deployment` — Define the Raspberry Pi evidence-gateway reference deployment

Specify a recoverable reference deployment in which a Raspberry Pi or laptop captures synthetic evidence while inference runs on a separately governed managed or campus-local server.

- Value: `deployable-open-reference`
- Estimated size: `medium`
- Requirements bindings: `nuclear-detector-pilot` (Reference deployment, resilience, and safety boundary)

#### Inputs

- Accepted measurement and inference contract proposals.
- Private-storage, network, backup, and retention requirements.

#### Outputs

- Reference deployment profile.
- Threat, privacy, recovery, and update model.
- Hardware-in-the-loop and service-unavailable test plan.

#### Changes

- Define private evidence, audit, queue, and export storage.
- Define bounded authenticated inference requests and signed receipts.
- Define network separation between student research, evidence intake, and inference workers.
- Define backup, restoration, power-loss, queue, and explicit-update behavior.

#### Acceptance

- The gateway needs no local LLM or GPU.
- Raw evidence remains authoritative on institution-controlled storage.
- The model worker requires no web-search tool or inference-time external egress.
- Experiments and deterministic analysis continue when the inference service is unavailable.
- No deployed model, workflow, or policy changes silently.

#### Non-goals

- Select production credentials or customer deployment paths.
- Operate an Internet-facing multi-tenant service.
- Integrate with a reactor, plant historian, medical system, or safety system.
- Authorize hardware procurement or deployment.

### `freeze-pilot-readiness` — Freeze pilot readiness and execution blockers

Assemble owner acceptance, contracts, synthetic fixtures, deployment profile, review roles, metrics, and stop conditions into a reviewed readiness disposition without granting execution authority.

- Value: `controlled-pilot-readiness`
- Estimated size: `small`
- Requirements bindings: `nuclear-detector-pilot` (Readiness, acceptance, and stop conditions)

#### Inputs

- Owner-routing record.
- Measurement contract and fixture proposals.
- Inference contract and evaluation plan.
- Reference deployment profile.

#### Outputs

- Immutable pilot-readiness revision.
- Explicit blockers and separately required authorizations.
- Implementation and synthetic-run task routing.

#### Changes

- Verify that every readiness requirement and stop condition in PILOT-UC-04-01 has evidence.
- Record unresolved architecture, safety, privacy, scientific, and deployment findings.
- Route implementation to accepted owner repositories.
- Require a later fresh authorization for any synthetic run.

#### Acceptance

- Readiness can be reproduced from exact public definitions and private deployment evidence.
- Unresolved findings remain blockers rather than assumed acceptance.
- Implementation routing creates no duplicate mothership capability.
- Readiness does not authorize regulated sources, instrument operation, inference, deployment, publication, or protected decisions.

#### Non-goals

- Execute the pilot.
- Close scientific, security, privacy, or radiation-safety review automatically.
- Publish private run evidence.
- Generalize the synthetic result to industrial nuclear use.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `prepare-nuclear-detector-pilot` | `select-pilot-owners` | Establishes accountable ownership and blockers before implementation. |
| `prepare-nuclear-detector-pilot` | `define-synthetic-measurement-contracts` | Defines the synthetic instrument, observation, calibration, and derivation evidence boundary. |
| `prepare-nuclear-detector-pilot` | `define-evidence-gated-inference` | Defines the bounded AI assistance and receipt boundary. |
| `prepare-nuclear-detector-pilot` | `define-reference-deployment` | Defines the recoverable Raspberry Pi gateway and remote inference deployment shape. |
| `prepare-nuclear-detector-pilot` | `freeze-pilot-readiness` | Produces the reviewed readiness and blocker record. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `select-pilot-owners` | Reviewed owner-routing record. | `define-synthetic-measurement-contracts` | Accepted owner-routing record. | Contract proposals require accepted capability ownership. |
| `select-pilot-owners` | Explicit owner acceptance, rejection, or blocker for each responsibility. | `define-evidence-gated-inference` | Selected inference transport owner. | Inference contracts require an accepted transport and deployment owner. |
| `define-synthetic-measurement-contracts` | Contract proposals owned by the selected repositories. | `define-reference-deployment` | Accepted measurement and inference contract proposals. | The gateway deployment depends on exact acquisition and evidence contracts. |
| `define-evidence-gated-inference` | Task-specific request and response schema proposal. | `define-reference-deployment` | Accepted measurement and inference contract proposals. | The gateway deployment depends on exact request, receipt, and service-degradation behavior. |
| `define-reference-deployment` | Reference deployment profile. | `freeze-pilot-readiness` | Reference deployment profile. | Readiness requires a reviewed deployment, recovery, and update model. |
