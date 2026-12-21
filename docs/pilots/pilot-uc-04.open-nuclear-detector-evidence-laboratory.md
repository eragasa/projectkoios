# PILOT-UC-04-01: Open nuclear detector evidence laboratory

## Record status

- **Pilot ID:** `PILOT-UC-04-01`
- **Definition status:** Draft
- **Execution status:** Not authorized
- **Use case:**
  [UC-04](../use-cases/uc-04.evidence-grounded-instrumented-assurance.md)
- **Evidence architecture:**
  [product architecture](../architecture/_system/product/index.md)
- **Application architecture:**
  [applications](../architecture.applications.md)
- **Workflow architecture:**
  [planned architecture](../architecture/_system/product/index.md#planned-architecture)

This definition does not authorize radioactive-source acquisition, possession,
transport, or use; detector energization; instrument operation; network
inference; software change; contract acceptance; scientific acceptance;
publication; release; deployment; or any nuclear, radiation-safety, medical, or
plant decision.

## Objective

Demonstrate one complete instrumented-evidence cycle for an open nuclear
physics teaching and research scenario: admit a bounded measurement
requirement and scientific method, observe synthetic detector pulses or an
approved public spectrum, retain instrument and calibration identity, derive a
spectrum and uncertainty evidence, obtain one evidence-gated AI proposal, and
record a human scientific review.

The pilot is a safe evidence-system demonstration. It is not a reactor model,
radiation-protection system, dosimetry system, isotope-identification authority,
or nuclear power-plant simulator.

## Bounded scope

The pilot contains:

- one synthetic or openly licensed measurement requirement;
- one admitted open scientific method or instructor-authored method;
- one synthetic detector identity;
- one electronic pulse generator, software pulse generator, or approved public
  spectrum fixture;
- one calibration relationship;
- one bounded observation generation;
- one deterministic histogram, calibration, or counting-statistics derivation;
- one deliberately injected evidence defect;
- one evidence-gated AI request;
- one human review question and disposition; and
- one portable evidence package.

The preferred first execution uses synthetic pulses and spectra only. A later
institution-authorized use of background radiation or a regulated source would
require a new pilot revision, radiation-safety review, facility authority,
source and instrument procedures, private run evidence, and separate execution
authorization.

## Exclusions

The pilot does not include:

- procurement or handling of radioactive material;
- reactor physics operations;
- criticality calculations for operational use;
- dose assessment or health-physics disposition;
- medical use;
- isotope identification as an authoritative conclusion;
- radiation alarm or interlock behavior;
- nuclear plant equipment control;
- safety-system integration;
- release, shipment, continued-operation, maintenance, or emergency decisions;
- automatic scientific acceptance;
- automatic compliance determination;
- autonomous Internet search by the AI;
- customer or protected plant data;
- redistribution of licensed standards or textbooks; or
- public release of private run evidence.

## Owner-routing record

| Owner | Routing disposition | Pilot responsibility |
|---|---|---|
| `projectkoios` | Accepted current owner | Use case, pilot definition, and cross-repository architecture |
| `projectkoios-nuclear` | Accepted local-only domain owner and documentation scaffold at revision `a5cec9dea63043d4d2d88e9c3ef42f450cbe558e`; no remote or implementation | Nuclear-specific synthetic detector identity, synthetic read-only pulse or spectrum acquisition contracts, evidence specializations, declared defect fixtures, domain output and evaluation schemas, scientific limitations, and conformance |
| `projectkoios-research` | Preserved owner boundary; exact pilot work requires owner acceptance | Research-program identity, review meaning, and scientific disposition boundary |
| `projectkoios-physkit` | Preserved reusable owner; exact pilot work requires owner acceptance | Generic units, counting statistics, calibration mathematics, uncertainty, and visualization |
| `projectkoios-references` | Preserved owner boundary; exact pilot work requires owner acceptance | Source and citation identity |
| `projectkoios-ingestion` | Preserved owner boundary; exact pilot work requires owner acceptance | Canonical source, observation, extract, and derivation evidence |
| `projectkoios-search` | Preserved owner boundary; exact pilot work requires owner acceptance | Retrieval over admitted evidence only |
| `projectkoios-applications` | Preserved composition owner; exact pilot work requires owner acceptance | Cross-capability pilot composition, policy, recipes, and outcomes |
| `projectkoios-workflow` | Preserved owner boundary; exact pilot work requires owner acceptance | Effect-free plans, runtime state, history, and reconciliation semantics |
| `projectkoios-api` and `projectkoios-web` | Preserved interface owners; exact pilot work requires owner acceptance | Bounded interfaces |
| Inference-transport owner | Unresolved blocker | Exact model transport, evidence bounds, no-search enforcement, hosted-provider selection, and receipts |
| Deployment owner | Unresolved blocker | Private storage, credentials, Raspberry Pi or workstation deployment, authorization, recovery, and update control |
| Scientific reviewer | External human role; assignment remains required | Method, calibration, uncertainty, and interpretation review |
| Radiation-safety authority | External human role outside this synthetic-only revision | Required only for a separately revised pilot involving regulated sources or operational radiation measurements |

The product-architecture route and local-only `projectkoios-nuclear` owner
scaffold are accepted, but this record grants no remote-creation or
implementation authority. Applications may depend on Nuclear and other reusable
owners. Nuclear may depend on generic PhysKit and owner-defined evidence
contracts. PhysKit and other generic owners must not import Nuclear, and Nuclear
must not import Applications.

Nuclear does not own inference transport, hosted-provider selection,
deployment, credentials or private storage, equipment control, regulated-source
behavior, isotope, dose, safety, or compliance authority, or scientific
acceptance. Inference transport and deployment remain blockers until named
owners accept exact contracts. Every other participating owner must also accept
its exact pilot work before executable work begins.

## Input classes

### Public inputs

- this use case and pilot definition;
- synthetic requirement and method fixtures;
- openly licensed reference material;
- deterministic synthetic pulse and spectrum fixtures;
- public instrument-protocol fixtures;
- schemas and conformance tests;
- public software baselines; and
- safe reference enclosure and circuit designs when separately reviewed.

### Private or deployment-owned inputs

- deployment configuration;
- user and reviewer identities;
- managed-inference credentials;
- private course material;
- private run evidence;
- local hardware inventory;
- institution-specific review records; and
- later customer-specific data under separate authorization.

Public records must not contain private paths, credentials, student records,
licensed source text, customer data, unpublished results, or deployment
details.

## Reference deployment

The intended reference deployment is:

```text
synthetic pulse or spectrum source
             ↓
read-only instrument adapter
             ↓
Raspberry Pi or laptop evidence gateway
             ↓
private evidence and audit store
             ↓
bounded request to managed or campus-local inference
             ↓
network-isolated model worker with no web-search tool
             ↓
signed response receipt
             ↓
human scientific review
```

The Raspberry Pi is an acquisition and evidence gateway, not the required LLM
computer. Deterministic acquisition and analysis continue when inference is
unavailable.

## Required readiness evidence

Before any execution, the pilot owner records:

1. accepted component and deployment ownership;
2. exact synthetic source and method rights;
3. source, fixture, software, and environment identities;
4. acquisition and storage bounds;
5. electrical safety review for any physical pulse generator;
6. confirmation that no regulated radioactive source is involved;
7. instrument-adapter read-only behavior;
8. raw-observation immutability;
9. calibration and uncertainty semantics;
10. inference purpose, model, runtime, evidence limits, and no-search policy;
11. prompt-injection and unsupported-citation tests;
12. review roles and non-approving outcomes;
13. backup, restoration, and interrupted-run behavior;
14. privacy and retention review; and
15. stop conditions.

If readiness is incomplete, the pilot remains documentation-only.

## Procedure

### Phase 0: Freeze the pilot revision

1. Record repository, component, contract, and fixture revisions.
2. Select synthetic-only or approved-public-data operation.
3. Freeze the measurement question, bounds, metrics, and stop conditions.
4. Record all unresolved owner and contract dependencies.
5. Confirm that the pilot grants no regulated-source or equipment-control
   authority.

### Phase 1: Admit the requirement and method

1. Create one synthetic measurement requirement, such as retaining a bounded
   pulse-height spectrum and calibration evidence for a teaching exercise.
2. Admit one open or instructor-authored method with exact identity and locator.
3. Review requirement, method role, and intended evidence separately.
4. Record units, observation bounds, calibration expectations, and review
   criteria.
5. Preserve missing or conflicting method evidence as a visible gap.

### Phase 2: Establish the synthetic instrument

1. Create stable identities for pulse source, acquisition channel, firmware or
   simulator revision, and configuration.
2. Record a calibration relationship between channel and represented energy or
   between acquisition interval and count rate.
3. Define an append-only lifecycle including configuration change and
   replacement behavior.
4. Verify that adapters cannot issue commands to any plant, reactor, medical,
   radiation-safety, or production system.

### Phase 3: Capture observations

1. Generate bounded deterministic pulses or import an approved public spectrum.
2. Record raw pulse or bin observations, timestamps where applicable, units,
   configuration, and quality flags.
3. Inject one declared defect, such as:

   - missing calibration;
   - channel offset;
   - dropped observation interval;
   - duplicate samples;
   - clock discontinuity;
   - configuration revision mismatch; or
   - unsupported source attribution.

4. Preserve the original observation generation and defect identity.
5. Do not silently repair, interpolate, or reinterpret the observation.

### Phase 4: Derive bounded scientific artifacts

1. Produce a histogram, energy-axis projection, count-rate estimate, or
   counting-statistics summary.
2. Record exact algorithm, software, parameters, units, exclusions, inputs,
   and output hashes.
3. Retain uncertainty assumptions and limitations.
4. Re-run the derivation and compare deterministic artifact identity.
5. Keep any candidate peak label separate from observed bin counts and
   calibration evidence.

### Phase 5: Exercise evidence-gated AI

1. The user may conduct Internet research separately.
2. The user explicitly admits any selected source with exact content identity
   and locator.
3. The inference request contains only the declared purpose, bounded admitted
   evidence, and strict output schema.
4. The model worker has no web-search tool and no external egress needed for
   inference.
5. The output may:

   - summarize the admitted spectrum and calibration;
   - identify missing evidence;
   - propose a non-authoritative candidate explanation;
   - compare admitted sources; or
   - prepare one scientific review question.

6. The output may not declare isotope identity, dose, safety, compliance,
   operational significance, or scientific acceptance.
7. Unsupported claims and citations fail closed.
8. Retain exact model, runtime, policy, prompt, evidence, output, and receipt
   identities.

### Phase 6: Conduct human review

1. Present one bounded question linking the proposal to raw observations,
   calibration, derivation, and admitted references.
2. The scientific reviewer can confirm correspondence, request correction,
   defer, or reject.
3. Confirmation records only the bounded reviewed meaning.
4. Original observations and AI proposals remain unchanged.
5. The review does not establish radiation-safety, regulatory, medical, or
   operational authority.

### Phase 7: Export and verify

1. Export requirement, method, instrument, calibration, observation,
   derivation, AI exchange, and review identities.
2. Verify package hashes without a hosted service.
3. Restore the private pilot state into a disposable environment.
4. Reproduce deterministic derivations or record bounded differences.
5. Confirm that no protected source text, credentials, private paths, or
   regulated-source records entered public artifacts.

### Phase 8: Harden upstream

1. Convert each generic defect into a synthetic regression fixture.
2. Route fixes and tests to the owning open-source repository.
3. Preserve customer or institution data outside upstream issues and fixtures.
4. Record security, measurement, AI, operational, and scientific hardening
   findings separately.
5. Produce a candidate release only after owner review.
6. Require explicit deployment approval for updates; no field system receives
   a silent model, workflow, or policy change.

## Metrics

The pilot records:

- source-locator resolution rate;
- instrument and calibration identity completeness;
- raw-observation retention and hash verification;
- deterministic derivation reproducibility;
- unit and uncertainty validation;
- injected-defect detection;
- unsupported-citation rejection;
- AI evidence-reference precision;
- insufficient-evidence behavior;
- human-review completion;
- evidence-package verification;
- backup and restoration result;
- inference-unavailable degradation behavior; and
- absence of equipment-control and protected-disposition effects.

Scientific metrics remain bounded to the synthetic or approved public fixture.
They do not establish detector performance or nuclear measurement validity.

## Acceptance evidence

A pilot revision may be technically accepted when reviewers verify that:

1. the entire run used synthetic or explicitly approved public evidence;
2. exact method, instrument, configuration, and calibration identities were
   retained;
3. raw observations remained immutable;
4. the deterministic artifact was reproducible within its declared identity
   semantics;
5. the injected defect remained visible and affected review appropriately;
6. the AI used only admitted evidence and produced no unsupported retained
   citation;
7. the human disposition remained append-only and bounded;
8. the exported package verified offline;
9. inference failure did not prevent deterministic acquisition and analysis;
10. no radioactive-source, dose, safety, reactor, plant-control, or compliance
    authority was exercised; and
11. reusable hardening evidence was routed upstream without protected data.

## Stop conditions

Stop the pilot immediately if:

- a regulated radioactive source or operational radiation measurement appears
  without separate authority;
- the apparatus exceeds its reviewed low-voltage electrical boundary;
- an adapter can issue a control command;
- evidence identity or raw observations cannot be preserved;
- a model receives undeclared evidence or network capability;
- private or licensed content is routed to a public artifact;
- the AI output is presented as isotope, dose, safety, compliance, or
  operational authority;
- a required human review is bypassed;
- an ambiguous effect would be repeated automatically; or
- restoration or integrity verification fails.

## Completion meaning

Completing this pilot demonstrates that Project Koios can connect a bounded
nuclear-physics teaching or research measurement scenario to traceable
instrument, calibration, observation, derivation, AI, and human-review evidence.

It does not establish:

- detector calibration or performance for operational use;
- isotope identity;
- radiation dose or safety;
- regulatory or quality compliance;
- reactor or plant-model validity;
- suitability for medical, environmental, safeguards, security, or operational
  use;
- external acceptance;
- permission to handle regulated sources; or
- permission to deploy in a nuclear facility.
