# PILOT-UC-04-03: Synthetic combined-cycle generation evidence research

## Record status

- **Pilot ID:** `PILOT-UC-04-03`
- **Definition status:** Draft
- **Execution status:** Not authorized
- **Use case:**
  [UC-04](../use-cases/uc-04.evidence-grounded-instrumented-assurance.md)
- **Evidence architecture:**
  [product architecture](../architecture/_system/product/index.md)
- **Generic application architecture and bounded incubation exception:**
  [applications](../architecture.applications.md)
- **Workflow architecture:**
  [planned architecture](../architecture/_system/product/index.md#planned-architecture)
- **Owner-routing task:**
  `projectkoios.tasks.scope-combined-cycle-generation-evidence-research`

This definition does not authorize access to a power plant, plant historian,
distributed-control system, turbine controller, protection system, emissions
monitor, maintenance-management system, market interface, fuel system, or
private plant record. It does not authorize simulation execution, network
services, inference, deployment, hardware operation, startup, shutdown,
synchronization, switching, dispatch, alarm response, protection, maintenance,
return to service, environmental or compliance disposition, commercial action,
or operational control.

## Research baselines

- `projectkoios-power` combined-cycle domain-contract, curriculum-research, and
  source baseline at commit
  `0ca4fbba2f7c9f21c873b6e39448512bf7672bf9`, including
  `docs/research/nc-state-power-coursework-basis.md`,
  `docs/research/combined-cycle-source-role-map.md`,
  `docs/research/combined-cycle-historical-reference-baseline.md`, and
  `docs/contracts/synthetic-combined-cycle-generation-evidence.md`. This commit
  does not contain the authoritative incubation artifact assigned by this
  architecture revision.
- Historical non-authoritative `projectkoios-applications` curriculum and
  composition input at commit
  `300fc4bd34796f7bab7c23162b156bc353f9c7a7`, path
  `docs/research/combined-cycle-generation-evidence-program.md`.

The architecture assigns bounded temporary incubation authority to Power, but
the owner-local authoritative incubation artifact does not yet exist. The next
Power output must create or adapt and commit that artifact from the historical
Applications input while preserving provenance. The Applications artifact is
retained only as non-authoritative research input; this revision neither stands
up nor modifies `projectkoios-applications`. Neither baseline registers a
contract, authorizes implementation, or grants operational authority.

## Objective

Define a safe, retrospective, fully synthetic or admitted-public evidence
research scenario for a generic gas-turbine combined-cycle generating plant.
The scenario should connect a frozen plant configuration to immutable thermal,
electrical, event, maintenance, commercial, and environmental observations;
transparent deterministic derivations; declared evidence defects; and separate
qualified human reviews.

The pilot is an evidence-system and curriculum demonstration. It is not a plant
simulator, operator-training simulator, digital twin, performance-acceptance
test, reliability authority, maintenance system, environmental-compliance
system, market system, asset-management authority, or operational decision
support system.

## Bounded research scope

A future revision may contain only:

- one fictional, generic combined-cycle plant identity;
- one frozen synthetic configuration with a gas turbine-generator,
  heat-recovery steam generator, steam turbine-generator, condenser or cooling
  boundary, declared auxiliary loads, synthetic fuel stream, and synthetic
  emissions observations;
- one bounded retrospective period represented by deterministic fixtures;
- immutable thermodynamic, electrical, event, maintenance, commercial, and
  environmental observations;
- explicit units, quantity roles, timestamps or reporting intervals, quality
  flags, reference conditions, and correction bases;
- deterministic heat-balance, heat-rate, efficiency, gross-versus-net output,
  availability, or evidence-quality derivations through accepted generic
  contracts;
- at least three declared missing, stale, conflicting, mismatched, duplicate,
  or invalid evidence conditions;
- separate technical, maintenance, financial, environmental, and final research
  review questions and dispositions; and
- one portable package verifiable without a live service.

The first case should remain retrospective. It must not represent an active
plant state requiring an operator response.

## Explicit exclusions

The pilot does not include:

- a real plant name, location, topology, asset identifier, equipment serial
  number, customer, utility, fuel contract, market position, permit, limit,
  setpoint, protection setting, credential, endpoint, or private record;
- connection to a historian, DCS, turbine control, PLC, SCADA/HMI, protection,
  emissions-monitoring, maintenance, fuel, market, or enterprise system;
- startup, shutdown, purge, ignition, synchronization, loading, unloading,
  dispatch, ramping, trip, alarm, emergency, protection, or operator procedure;
- work authorization, isolation, lockout/tagout, inspection release, outage
  execution, maintenance deferral, return to service, or continued-operation
  disposition;
- physical performance testing, emissions testing, water-chemistry control, or
  environmental sampling;
- automatic cause analysis, reliability determination, contractual acceptance,
  compliance determination, budget approval, or operational recommendation;
- installation, execution, pinning, integration, or adoption of a simulator,
  plant model, protocol service, dashboard, AI model, or external component;
- customer, utility, facility, market, regulated, export-controlled, licensed,
  or protected operational data; or
- publication or external filing of private evidence.

## Owner-routing decision

Product architecture assigns reusable power-domain identities and synthetic
evidence semantics to `projectkoios-power` across bounded electrical-power
systems, including low-voltage DC, grid-facing power evidence, utility-scale
generation, and plant-level electrical and thermal-generation specializations.
For this pilot, that responsibility includes fictional plant, train, generating
asset, configuration, measurement, event, performance, outage,
maintenance-link, environmental-link, defect, output, evaluation, and
limitation semantics.

This is a domain-ownership decision, not blanket contract acceptance or
implementation authorization. For PILOT-UC-04-03 only, `projectkoios-power`
also temporarily holds authority for the bounded incubation of the scenario
policy, evidence recipe, review-question candidates, and composition-candidate
material needed by this pilot. Commit
`0ca4fbba2f7c9f21c873b6e39448512bf7672bf9` does not contain that authoritative
incubation artifact; the next Power output must create or adapt and commit it
from the historical non-authoritative input. That bounded incubation does not
assign generic Applications ownership, workflow or runtime behavior, services,
simulation, interfaces, deployment, or
protected outcomes to Power. Generic thermodynamic, electrical, calibration,
uncertainty, heat-balance, integration, and visualization mathematics remain
with PhysKit. Generic models and simulator integrations remain with
Simulations. Generic evidence, Workflow, interface, deployment, and qualified
human-authority boundaries remain unchanged. No new repository, namespace,
remote, package, or operational authority is created by this pilot definition.

## Migration trigger and gate

Migration becomes eligible only after the Power-owned authoritative incubation
artifact has been committed and a concrete destination-owner proposal provides
all of the following:

1. the exact authoritative Power incubation-artifact revision;
2. a complete inventory of the scenario policy, evidence recipe,
   review-question candidates, and composition-candidate material proposed for
   transfer;
3. provenance-preserving transfer, compatibility, and consumer-transition
   rules;
4. dependency review proving that reusable Power, PhysKit, Simulations, generic
   evidence, and Workflow boundaries remain one-way and unchanged;
5. confirmation that workflow/runtime, services, simulation, interfaces,
   deployment, protected outcomes, and human authority are outside the
   transfer; and
6. acceptance by the materially affected owners.

Passing this gate does not transfer authority. Authority remains with
`projectkoios-power` until a separately accepted Project Koios architecture
revision names the destination owner, effective revision, exact transferred
scope, and remaining Power responsibilities. No repository creation or
modification is implied by the trigger or gate.

## Candidate owner-routing record

| Owner or role | Candidate disposition | Research responsibility |
|---|---|---|
| `projectkoios` | Accepted current product owner | Use case, pilot definition, cross-repository architecture, authoritative task, and owner decision |
| `projectkoios-power` | Accepted reusable power-domain owner and temporary PILOT-UC-04-03 incubation authority; the authoritative incubation artifact still must be created or adapted and committed; individual contracts remain unimplemented | Synthetic plant, train, electrical and thermal-generation asset, configuration, measurement, event, performance, outage, maintenance-link, environmental-link, defect, output, evaluation, and limitation semantics; plus creation and stewardship of only this pilot's scenario policy, evidence recipe, review-question candidates, and composition-candidate material |
| `projectkoios-physkit` | Preserved reusable owner; exact work requires acceptance | Generic thermodynamics, electrical and physical relations, units, quantities, heat balances, efficiency, calibration, uncertainty, numerical integration, and visualization |
| `projectkoios-simulations` | Preserved reusable owner; exact work requires acceptance | Generic simulation abstractions, simulator-neutral configuration and result identity, and separately governed provider integrations |
| `projectkoios-applications` | Preserved generic application owner; not the current authority for this pilot's bounded incubation and not modified by this revision | Generic cross-capability applications outside the temporary PILOT-UC-04-03 Power incubation; historical input at `300fc4bd34796f7bab7c23162b156bc353f9c7a7` remains non-authoritative |
| References, Ingestion, and Search owners | Preserved evidence-owner boundaries | Source and citation identity, canonical admitted evidence, immutable source and observation evidence, and retrieval over admitted evidence |
| `projectkoios-workflow` | Preserved generic owner; no execution authorized | Plans, runtime state, history, replay, reconciliation, and effect semantics |
| `projectkoios-api` and `projectkoios-web` | Preserved interface owners; unused by this revision | Bounded interfaces after exact owner acceptance |
| Inference and deployment owners | Separate and unused | No inference, credentials, private storage, service, or deployment is part of this revision |
| Technical-performance reviewer | External qualified human role | Method, system boundary, measurement, heat balance, performance, and limitation review |
| Maintenance and reliability reviewer | External qualified human role | Event, inspection, maintenance, outage, and reliability-evidence review |
| Financial or asset reviewer | External qualified human role | Cost, risk, capital, O&M, and asset-management review |
| Environmental or compliance reviewer | External qualified human role | Source, applicability, method, environmental evidence, and protected disposition |
| Plant operational authority | External protected human and organizational role | Never assigned to software; no operational decision is made by this pilot |

## Curriculum and research modules

The application plan defines twelve subject modules plus a capstone:

1. evidence, ownership, and authority;
2. thermodynamic foundations;
3. gas-turbine train;
4. heat-recovery and steam-bottoming cycle;
5. balance of plant and plant electrical systems;
6. instrumentation and data quality;
7. performance and heat-rate evidence;
8. availability, reliability, and event evidence;
9. maintenance and outage management;
10. utility business, economics, and asset management;
11. environmental and compliance evidence;
12. integrated management review; and
13. a synthetic retrospective capstone.

For this pilot revision, Power holds temporary authority to create or adapt and
commit an owner-local authoritative artifact for the curriculum sequence,
scenario policy, evidence recipe, exercises, review-question candidates, and
composition candidates. Commit
`0ca4fbba2f7c9f21c873b6e39448512bf7672bf9` supplies the domain-contract,
curriculum-research, and source baseline but not that artifact. This is not
generic Applications ownership and does not include workflow/runtime, services,
simulation, interfaces, deployment, or protected outcomes. Reusable domain
identities and evidence meaning remain within the accepted Power boundary.
Mathematical relations remain with PhysKit. Generic simulation and provider
integrations remain with Simulations.

## Evidence shape

The intended documentation-only flow is:

```text
public curriculum and technical references
             ↓
owner-routing and evidence-definition review
             ↓
frozen fictional plant configuration
             ↓
deterministic retrospective observation fixtures
             ↓
accepted generic-math derivation links
             ↓
declared defects and bounded automated assessments
             ↓
separate technical, maintenance, financial, and environmental reviews
             ↓
offline-verifiable research package
```

There is no live plant, simulator, protocol, inference, workflow, interface, or
deployment in this revision.

## Evidence classes

### Plant and asset configuration

Candidate future records may identify a fictional plant, train, gas turbine,
HRSG, steam turbine, generators, condenser or cooling boundary, auxiliary
systems, fuel boundary, emissions-control boundary, meters, configuration, and
revision relationships. They must not identify a real plant or operational
asset.

### Raw observations

Candidate fixtures may contain synthetic ambient, fuel, thermal-state,
electrical-output, auxiliary-load, event, inspection, maintenance, cost, and
environmental observations with explicit units, time basis, quality, source
role, and configuration identity. Raw observations remain immutable.

### Deterministic derivations

Candidate derivations may include bounded heat balance, gross and net output,
auxiliary consumption, heat rate, efficiency, availability, event totals, or
evidence-quality results. Every derivation must identify exact inputs,
mathematics, software, parameters, reference conditions, exclusions,
uncertainty assumptions, and output identity.

### Declared defects

At least three defects should be visible, such as:

- configuration revision mismatch;
- missing fuel quality or reference condition;
- gross-versus-net role conflict;
- stale ambient observation;
- missing auxiliary-load interval;
- duplicate event;
- unsupported outage classification;
- unresolved inspection finding;
- missing emissions-method identity; or
- conflicting cost basis.

Defects must not be silently repaired or converted into inferred evidence.

### Automated assessments

Automated outcomes may be only bounded correspondence states such as
`supported`, `contradicted`, or `insufficient_evidence`. They must not approve
performance, reliability, maintenance, expenditure, compliance, operation, or
publication.

### Human reviews

Technical, maintenance, financial, environmental, and final research reviews
remain distinct. A reviewer can confirm correspondence, request correction,
defer, reject, or forward the matter to a separately governed protected
process. Role attribution does not authenticate qualification by itself.

## Source baseline

### Public identity and context sources

The research basis uses official NC State, publisher, professional-body, and
government pages, including:

- NC State M.S. in Electric Power Systems Engineering:
  <https://ece.ncsu.edu/grad/masters/epse/>
- NC State MAE 302 Engineering Thermodynamics II:
  <https://engineeringonline.ncsu.edu/mae-302-engineering-thermodynamics-ii/>
- NC State MAE 501 syllabus:
  <https://engineeringonline.ncsu.edu/wp-content/uploads/sites/280/2026/01/MAE501_Spring_2026_Syllabus.pdf>
- NC State ECE 585 syllabus:
  <https://engineeringonline.ncsu.edu/wp-content/uploads/sites/280/2025/08/Fall-2025-ECE-585-Business-of-Electric-Utility-Syllabus-rev2-20250817.pdf>
- NC State Maintenance and Reliability Management:
  <https://lifelonglearning.ncsu.edu/maintenance-and-reliability-management-diploma/>
- NC State Facilities Engineering:
  <https://mem.grad.ncsu.edu/engineering-management-concentrations/facilities-engineering/>
- ASME PTC 22:
  <https://www.asme.org/codes-standards/find-codes-standards/gas-turbines>
- ASME PTC 46:
  <https://www.asme.org/codes-standards/find-codes-standards/overall-plant-performance>
- NERC GADS instructions:
  <https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system/gads-conventional/data-reporting-instructions--templates>
- U.S. DOE/NETL Cost and Performance Baseline:
  <https://netl.doe.gov/NETLVol1BaselineTool>
- U.S. EPA stationary combustion turbines:
  <https://www.epa.gov/stationary-sources-air-pollution/stationary-gas-and-combustion-turbines-new-source-performance>
- ISO 55001:
  <https://committee.iso.org/sites/tc251/home/projects/published/iso-55001.html>

A linked source explains terminology or method context only under its declared
role. A link does not establish applicability, compliance, acceptance, or
permission to use copyrighted content beyond its terms.

### Pinned private historical sources

Project Koios References has registered and byte-verified five
operator-provided, copyright-restricted candidates:

- G. R. Nagpal, *Power Plant Engineering*, 15th ed., 4th reprint, 2006;
- Meherwan P. Boyce, *Gas Turbine Engineering Handbook*, 2nd ed., 2002;
- Rolf Kehlhofer, *Combined-Cycle Gas & Steam Turbine Power Plants*, PennWell,
  1997; edition number not established;
- ASME PTC 22-2014, *Gas Turbines*; and
- ASME PTC 46-1996, *Performance Test Code on Overall Plant Performance*.

The private acquisition identity is
`acquisition-manifest:sha256:790156889846ff35c5e50ec2db1b37bcc31a5da16876802b3ce69c47098888f4`.
A bounded extraction pass completed for all five source-byte identities. A
private Boyce OCR corpus covering all 816 PDF pages is identified by
`private-ocr-corpus:sha256:dbb7fbea92b38230aed3a670bde91328c1fb7f0965b992f4e775d0c9a9229167`.
Raw extraction and OCR do not establish canonical identity, rights, text
accuracy, scientific validity, faithful transcription, or reference acceptance.
The Boyce native transcript remains corrupt, and OCR claim-level use remains
blocked pending rendered-page comparison and independent proofreading. All
sources and generated artifacts remain outside Git and may not be published or
redistributed.

The source-role, rights, and reviewed twelve-contract Draft domain boundary are
frozen by `projectkoios-power` commit
`0ca4fbba2f7c9f21c873b6e39448512bf7672bf9`. That commit does not contain the
Power-owned authoritative PILOT-UC-04-03 incubation artifact required as the
next owner output. The earlier `projectkoios-applications` commit
`7cdf9b01d9b395dc32ad07784007c257a8832ec9` remains historical,
non-authoritative research input only. No Applications repository action is
required. The contracts are not accepted, registered, implemented, or
fixture-backed.

The supplied PTC editions are historical. Current-edition migration to ASME
PTC 22-2023 and ASME PTC 46-2015 (R2025) remains blocked until those editions
are lawfully available, reviewed, and incorporated through an accepted
revision. No current-PTC conformance claim is permitted.

## Required planning evidence

Before the pilot can move beyond documentary research, the owner task must
record:

1. the accepted `projectkoios-power` utility-scale generation-domain routing and
   its exact contract boundary;
2. exact dependency direction and prohibited imports;
3. accepted PhysKit and generic evidence contract IDs and versions;
4. accepted plant-domain identity, configuration, observation, event, outage,
   performance, maintenance-link, environmental-link, defect, assessment,
   review, package, and limitation contracts, or explicit blockers;
5. creation or adaptation and commit of a Power-owned authoritative
   PILOT-UC-04-03 incubation artifact from the declared historical
   non-authoritative Applications input;
6. Power-owner review of that artifact's scenario policy, evidence recipe,
   review-question candidates, composition candidates, and non-authoritative
   outcome boundary;
7. the migration-eligibility gate, including exact artifact revision and
   inventory, destination-owner proposal, provenance and compatibility rules,
   dependency review, and materially affected owner acceptance, with explicit
   confirmation that only a separately accepted architecture revision can
   transfer authority;
8. Simulations acceptance of any generic model or provider role;
9. exact public and private source, fixture, edition, hash, and rights
   identities;
10. a threat and privacy review proving that no live plant or protected data is
    involved;
11. exact technical, maintenance, financial, environmental, and final reviewer
    roles;
12. stop conditions and fail-closed behavior; and
13. separate authorization for implementation and for any later run.

If any item is incomplete, the pilot remains documentation-only.

## Proposed research phases

### Phase 0 — Freeze the documentary revision

1. Record the pilot, task, and exact Power boundary revision plus any declared
   historical non-authoritative input.
2. Freeze exclusions, source roles, owner candidates, migration gate, and stop
   conditions.
3. Confirm that the accepted Power owner route and bounded incubation do not
   imply generic Applications ownership, contract acceptance, implementation,
   execution, or operation.

### Phase 1 — Record the Power owner boundary

1. Inventory reusable plant, train, asset, configuration, performance, event,
   maintenance-link, environmental-link, and limitation semantics owned by
   `projectkoios-power`.
2. Separate reusable Power-domain specialization and the bounded PILOT-UC-04-03
   incubation from generic PhysKit mathematics, Simulations abstractions,
   generic Applications ownership, and generic evidence.
3. Preserve Workflow, runtime, service, interface, deployment, protected-
   outcome, and human-authority boundaries.
4. Record the non-automatic migration gate and separately accepted
   architecture-transfer requirement.
5. Record exact contract identities as accepted or blocked without creating an
   implementation by inference.

### Phase 2 — Freeze curriculum and reference roles

1. Review the Power domain-contract, curriculum-research, and source baseline at
   `0ca4fbba2f7c9f21c873b6e39448512bf7672bf9`, treating any earlier Applications
   plan only as historical non-authoritative input.
2. Create or adapt and commit the owner-local authoritative Power incubation
   artifact for the scenario policy, evidence recipe, review-question
   candidates, and composition candidates, preserving provenance.
3. Classify academic, textbook, standard, government, manufacturer, private
   candidate, and public-data sources by evidence role and rights boundary.
4. Select no simulator or operating manual.
5. Preserve exact editions, byte identities, acquisition evidence, rights
   limits, supersession status, and version dates for future use.
6. Keep current-PTC migration and canonical References acceptance as explicit
   blockers.

### Phase 3 — Define the synthetic evidence boundary

1. Define the fictional plant and configuration identity requirements.
2. Define raw observation roles and quality semantics.
3. Bind derivations to accepted generic mathematics.
4. Define defects and fail-closed assessments.
5. Define separate review roles and non-authoritative outcomes.

### Phase 4 — Prepare deterministic fixtures

1. Create only synthetic or explicitly admitted public fixture plans.
2. Exclude real facility topology, identifiers, limits, setpoints, and operating
   records.
3. Include declared thermodynamic, electrical, event, maintenance, commercial,
   and environmental defects.
4. Require exact hashes and reproducibility.

No fixture generation is authorized by this documentary phase.

### Phase 5 — Freeze readiness

1. Verify owner, contract, source, rights, privacy, security, scientific, and
   review evidence.
2. Record unresolved findings as blockers.
3. Require the committed Power-owned authoritative incubation artifact before
   readiness can close.
4. Keep the bounded incubation authority in Power unless and until a separately
   accepted architecture revision records a gated migration.
5. Route future implementation only to accepted owner repositories.
6. Require separate implementation and run authorization.

## Metrics for a later synthetic revision

A later authorized synthetic revision may record:

- plant and configuration identity completeness;
- unit, quantity-role, time-basis, quality, and reference-condition validation;
- immutable raw-observation retention;
- deterministic derivation reproducibility;
- declared-defect detection;
- gross-versus-net boundary consistency;
- heat-rate and efficiency evidence completeness;
- event and outage classification completeness;
- maintenance and inspection evidence linkage;
- environmental method and source linkage;
- separate review-role completion;
- evidence-package integrity and restoration; and
- absence of live connection, control, operational procedure, protected data,
  and autonomous protected dispositions.

These metrics would establish only bounded synthetic evidence-system behavior.
They would not establish plant fidelity, performance, reliability, safety,
compliance, commercial value, or operational fitness.

## Stop conditions

Stop planning or any later work immediately if:

- utility-scale generation semantics are assigned outside the accepted
  `projectkoios-power` boundary without a new architecture decision;
- commit `0ca4fbba2f7c9f21c873b6e39448512bf7672bf9` is represented as already
  containing the authoritative incubation artifact rather than as the
  domain-contract, curriculum-research, and source baseline;
- the PILOT-UC-04-03 scenario policy, evidence recipe, review-question
  candidates, or composition-candidate authority is treated as migrated merely
  because the eligibility gate is satisfied, or without a separately accepted
  architecture revision naming the destination and effective transfer;
- the bounded Power incubation is expanded into generic Applications,
  workflow/runtime, services, simulation, interfaces, deployment, protected
  outcomes, or human authority;
- a real plant, customer, utility, market, fuel, environmental, maintenance, or
  facility identity or record enters a public artifact;
- a live endpoint, historian, controller, protection system, emissions monitor,
  maintenance system, market interface, credential, command, setpoint, or
  operating limit enters scope;
- an academic or evidence exercise becomes an operating, maintenance,
  alarm-response, dispatch, safety, environmental, or compliance procedure;
- a simulator, model, service, package, or candidate is installed, executed,
  pinned, integrated, or selected without its own task and authorization;
- raw evidence is silently corrected or a declared defect is hidden;
- an automated output is presented as performance acceptance, reliability,
  maintenance, budget, compliance, safety, or operational authority;
- required qualified human review is bypassed;
- a protected source or extraction artifact is copied, published, or
  redistributed without verified authority; or
- package integrity or restoration cannot be verified.

## Completion meaning

Completing this pilot definition and its owner-routing task would establish a
reviewable documentary boundary for future synthetic combined-cycle generation
evidence research.

It would establish that Power temporarily holds authority to create, review,
and steward the narrow PILOT-UC-04-03 scenario policy, evidence recipe,
review-question candidates, and composition-candidate material until a
separately accepted architecture revision records a gated migration. It would
not claim that the authoritative incubation artifact already exists at commit
`0ca4fbba2f7c9f21c873b6e39448512bf7672bf9`.

It would not establish:

- generic Applications ownership in Power or a transfer to another owner;
- acceptance or implementation of any specific generation-domain contract;
- a new generation repository, namespace, package, or remote;
- an implemented application, simulator, workflow, interface, or deployment;
- a valid plant model, heat balance, performance test, reliability assessment,
  maintenance plan, asset plan, environmental record, or financial analysis;
- compliance, safety, commercial, scientific, or operational acceptance;
- permission to use real plant data; or
- permission to connect, test, operate, maintain, dispatch, control, publish, or
  act.
