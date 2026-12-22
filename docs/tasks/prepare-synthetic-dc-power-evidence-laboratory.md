<!-- Generated from specs/json/tasks/prepare-synthetic-dc-power-evidence-laboratory.json. -->

# Prepare the synthetic DC power evidence laboratory pilot

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/prepare-synthetic-dc-power-evidence-laboratory.json`](../../specs/json/tasks/prepare-synthetic-dc-power-evidence-laboratory.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/prepare-synthetic-dc-power-evidence-laboratory.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.prepare-synthetic-dc-power-evidence-laboratory`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `32f15fd8fe12a9c3db1b86f9a15b6516c240adf6f8a18b6453a8b14d69403f64`

## Purpose

Define the owner routing, deterministic synthetic measurement contracts, read-only candidate-stack review, and readiness boundary needed to make PILOT-UC-04-02 implementation-ready without authorizing hardware operation, mains or grid connection, switching, dispatch, protection, SCADA commands, inference, deployment, adoption, or operational authority.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.prepare-synthetic-dc-power-evidence-laboratory#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `instrumented-assurance-use-case` | docs/use-cases/uc-04.evidence-grounded-instrumented-assurance.md | `c8435342b78b42c55e4df324c7b55f1ea6c16cbe4b93df191c1950f811ac195b` | 16489 |
| `synthetic-dc-power-pilot` | docs/pilots/pilot-uc-04.synthetic-dc-power-evidence-laboratory.md | `82f5367f6ef763469e630c41a953c916ed1e422a6d45516a23142340e322578b` | 18784 |

## Tasks

### `prepare-synthetic-dc-power-pilot` — Prepare the synthetic DC power evidence pilot

Produce a reviewed implementation boundary and readiness record for a fixture-only 12--24 V DC evidence cycle that preserves domain identity, raw observation, deterministic derivation, defect, and human-review distinctions.

- Value: `evidence-grounded-instrumentation`
- Estimated size: `large`
- Requirements bindings: `instrumented-assurance-use-case` (Cross-domain instrumented-assurance requirements), `synthetic-dc-power-pilot` (Fixture-only synthetic DC power pilot boundary)

#### Inputs

- UC-04 instrumented-assurance outcome.
- PILOT-UC-04-02 fixture-only synthetic DC power boundary.

#### Outputs

- Reviewed owner and contract routing.
- Deterministic synthetic fixture and evidence plan.
- Candidate-stack review record.
- Pilot readiness and blocker record.

#### Changes

- Coordinate the bounded planning tasks without implementing duplicate capability ownership in the mothership repository or authorizing an execution path.

#### Acceptance

- Every executable, protocol, interface, or effectful responsibility has an accepted owner or remains an explicit blocker.
- The first pilot revision uses deterministic synthetic fixture bytes representing only 12--24 V DC measurements.
- The plan contains no physical energization, mains, grid tie, switching, dispatch, protection, SCADA or PLC command, inference, deployment, compliance, or operational behavior.
- Candidate components remain documentary observations requiring later exact-version, license, security, and owner review.
- Implementation and any later run remain separately authorized.

#### Non-goals

- Operate or energize power equipment.
- Create a remote or publish a repository.
- Implement capability contracts in the mothership repository.
- Adopt, install, execute, pin, or integrate a simulator, protocol service, SCADA/HMI, PLC, inference service, or deployment.
- Authorize electrical, compliance, protection, dispatch, or operational decisions.

### `establish-power-domain-routing` — Establish power-domain capability routing

Confirm the smallest local-only Power owner boundary while preserving generic PhysKit, Simulations, Applications, evidence, Workflow, API, Web, inference, deployment, and protected human authority boundaries.

- Value: `architecture-clarity`
- Estimated size: `medium`
- Requirements bindings: `synthetic-dc-power-pilot` (Power owner candidates, dependency direction, and exclusions)

#### Inputs

- Current Project Koios product and application architecture.
- Current PhysKit, Simulations, Applications, and evidence-owner boundaries.
- PILOT-UC-04-02 owner candidates and exclusions.

#### Outputs

- Reviewed owner-routing record.
- Documentation-only projectkoios-power scaffold.
- Explicit owner acceptance, deferral, or blocker for each later responsibility.

#### Changes

- Assign power-domain synthetic identities, evidence specializations, declared defects, output and evaluation schemas, conformance, and scientific limitations to projectkoios-power.
- Keep generic physics and mathematics in projectkoios-physkit.
- Keep generic simulation abstractions and provider integrations in projectkoios-simulations.
- Keep cross-capability composition in projectkoios-applications.
- Keep evidence, workflow, interfaces, inference, deployment, equipment control, and protected authority with their separate owners.
- Record dependency direction and prohibited imports.

#### Acceptance

- The mothership retains product architecture and does not absorb Power, simulation, application, interface, or runtime implementations.
- Power owns no generic mathematics, generic simulator, application composition, protocol transport, SCADA/HMI, PLC runtime, inference, deployment, or equipment control.
- PhysKit, Simulations, and generic evidence owners do not import Power, and Power does not import Applications.
- The scaffold has no implementation tree and no configured remote.
- Unaccepted later ownership remains an explicit blocker rather than being inferred.

#### Non-goals

- Create source modules, schemas, fixtures, services, or packages.
- Create or configure a remote.
- Modify PhysKit, Simulations, Applications, or another component owner.
- Treat the pilot record as implementation or execution acceptance.
- Assign electrical-safety, compliance, dispatch, protection, operational, or scientific authority to software.

### `define-synthetic-dc-evidence-contracts` — Define synthetic DC power measurement and evidence contracts

Specify the smallest Power-owned contracts for deterministic synthetic source, load, storage, topology, meter, configuration, observation, domain derivation-link, defect, output, evaluation, and limitation records without duplicating generic mathematics or evidence contracts.

- Value: `measurement-provenance`
- Estimated size: `large`
- Requirements bindings: `instrumented-assurance-use-case` (Instrument, observation, derivation, and evidence requirements), `synthetic-dc-power-pilot` (Synthetic DC identity, fixture, defect, and authority boundary)

#### Inputs

- Fixture-only 12--24 V DC pilot scope.
- Reviewed owner-routing record.
- Exact accepted PhysKit and generic evidence contracts, or explicit unbound blockers.

#### Outputs

- Power-owned Draft contract proposals.
- Deterministic nominal and defect fixture plan.
- Conformance and evaluation plan.
- Explicit scientific and authority limitations.

#### Changes

- Define stable synthetic source, load, storage, topology, branch, meter, simulator-or-generator, and configuration identities.
- Define immutable raw voltage, current, timestamp-or-sample-index, unit, quantity-role, sign-convention, and quality-flag observations without silent correction.
- Define domain links to generic power, energy, balance, calibration, uncertainty, and evidence derivations without reimplementing them.
- Define missing calibration or unit binding, stale time, sign conflict, topology mismatch, missing interval, duplicate sample, and invalid-value defect candidates.
- Define bounded output and evaluation schemas that reject control, protection, dispatch, compliance, and operational conclusions.

#### Acceptance

- Fixtures are deterministic, synthetic, and limited to represented 12--24 V DC values.
- Raw observations remain distinct from derived artifacts, defect declarations, evaluations, and reviewed conclusions.
- Units, quantity roles, sign conventions, topology revision, uncertainty assumptions, exclusions, parameters, and software identities are explicit.
- Generic PhysKit mathematics and generic evidence identity remain external exact dependencies or explicit blockers.
- No contract grants hardware, mains, grid tie, switching, dispatch, protection, SCADA/PLC command, compliance, operational, or scientific authority.

#### Non-goals

- Implement a power-flow, circuit, battery, converter, protection, or control model.
- Implement a telemetry server, protocol adapter, SCADA/HMI, PLC runtime, API, Web UI, workflow, inference client, or deployment adapter.
- Qualify a physical meter, microgrid, source, storage device, load, controller, or protection scheme.
- Use customer, utility, facility, or live operational data.

### `review-read-only-reference-stack` — Review the non-adoptive read-only reference stack

Produce a documentary comparison of candidate open-source simulation, telemetry-projection, OPC UA building-block, and local visualization components without downloading, installing, executing, pinning, integrating, or selecting them.

- Value: `bounded-reference-architecture`
- Estimated size: `medium`
- Requirements bindings: `synthetic-dc-power-pilot` (Candidate external reference stack and read-only exclusions)

#### Inputs

- PILOT-UC-04-02 read-only and no-control boundary.
- Official project source URLs and observed project roles.
- Current Project Koios owner routing.

#### Outputs

- Candidate comparison with exact source URLs and observed roles.
- Future exact-version, license, security, dependency, and maintenance review requirements.
- Leading fixture-only architecture hypothesis and explicit deferred or out-of-scope candidates.

#### Changes

- Document FUXA with synthetic MQTT or Modbus telemetry plus pandapower or a deterministic power model as the leading hypothesis for later review.
- Document Rapid SCADA as a later heavier candidate.
- Document GridLAB-D and mosaik as simulation or co-simulation candidates.
- Document open62541 as a possible OPC UA device-simulation building block.
- Defer or exclude OpenPLC v4, MiniCPS, and Conpot from the first read-only pilot because their primary roles introduce control or security-research concerns outside the bounded evidence objective.
- State that no candidate is adopted and no command path is permitted.

#### Acceptance

- Every candidate entry cites an exact official source URL and separates observed role from Project Koios evaluation.
- License observations are provisional until a later exact-version and dependency review.
- The leading hypothesis permits only synthetic unidirectional telemetry into a read-only presentation surface.
- No live service, download, installation, process, container, package, endpoint, command, integration, pin, or adopted architecture is created.
- Any future execution requires a new task, exact owner acceptance, threat review, and separate authorization.

#### Non-goals

- Select production software.
- Build a SCADA stack.
- Verify protocol security or product fitness.
- Create network services or device simulators.
- Authorize physical or operational use.

### `freeze-power-pilot-readiness` — Freeze power pilot readiness and execution blockers

Assemble owner acceptance, contract proposals, deterministic fixtures, candidate review, review roles, metrics, and stop conditions into a reviewed readiness disposition without granting implementation or execution authority.

- Value: `controlled-pilot-readiness`
- Estimated size: `small`
- Requirements bindings: `synthetic-dc-power-pilot` (Readiness, acceptance, and stop conditions)

#### Inputs

- Reviewed owner-routing record.
- Synthetic DC contract and fixture proposals.
- Candidate-stack review record.

#### Outputs

- Immutable pilot-readiness revision.
- Explicit blockers and separately required authorizations.
- Implementation and later synthetic-run task routing.

#### Changes

- Verify that every readiness requirement and stop condition in PILOT-UC-04-02 has evidence.
- Record unresolved architecture, license, security, scientific, evidence, interface, and deployment findings.
- Route implementation only to accepted owner repositories.
- Require a later fresh authorization for implementation, candidate acquisition, service execution, or any synthetic run beyond static fixture verification.

#### Acceptance

- Readiness can be reproduced from exact public definitions and fixture identities.
- Unresolved findings remain blockers rather than assumed acceptance.
- Implementation routing creates no duplicate mothership, PhysKit, Simulations, Applications, evidence, workflow, interface, inference, or deployment capability.
- Readiness does not authorize hardware, mains, grid tie, switching, dispatch, protection, SCADA/PLC commands, candidate adoption or execution, inference, deployment, publication, or protected decisions.

#### Non-goals

- Execute the pilot.
- Download, install, run, pin, integrate, or adopt a candidate component.
- Close scientific, electrical-safety, security, privacy, compliance, protection, or operational review automatically.
- Publish private run evidence.
- Generalize the synthetic result to a physical or operational power system.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `prepare-synthetic-dc-power-pilot` | `establish-power-domain-routing` | Establishes accountable capability ownership, dependency direction, and blockers before implementation. |
| `prepare-synthetic-dc-power-pilot` | `define-synthetic-dc-evidence-contracts` | Defines the synthetic identities, observations, domain links, defects, outputs, evaluations, and limitations. |
| `prepare-synthetic-dc-power-pilot` | `review-read-only-reference-stack` | Documents candidate roles and exclusions without adoption or execution. |
| `prepare-synthetic-dc-power-pilot` | `freeze-power-pilot-readiness` | Produces the reviewed readiness and blocker record. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `establish-power-domain-routing` | Reviewed owner-routing record. | `define-synthetic-dc-evidence-contracts` | Reviewed owner-routing record. | Contract proposals require accepted capability ownership and dependency direction. |
| `establish-power-domain-routing` | Explicit owner acceptance, deferral, or blocker for each later responsibility. | `review-read-only-reference-stack` | Current Project Koios owner routing. | Candidate evaluation must preserve existing capability and effect ownership. |
| `define-synthetic-dc-evidence-contracts` | Power-owned Draft contract proposals. | `freeze-power-pilot-readiness` | Synthetic DC contract and fixture proposals. | Readiness requires exact domain contract and fixture proposals. |
| `review-read-only-reference-stack` | Candidate comparison with exact source URLs and observed roles. | `freeze-power-pilot-readiness` | Candidate-stack review record. | Readiness must retain candidate non-adoption, license, security, and role blockers. |
