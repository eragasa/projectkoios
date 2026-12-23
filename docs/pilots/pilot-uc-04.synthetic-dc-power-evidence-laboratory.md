# PILOT-UC-04-02: Synthetic DC power evidence laboratory

## Record status

- **Pilot ID:** `PILOT-UC-04-02`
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

This definition does not authorize voltage application, hardware energization,
mains connection, grid tie, switching, dispatch, protection, relay action,
SCADA or PLC commands, instrument operation, network-service execution,
inference, deployment, software adoption, scientific acceptance, compliance
disposition, publication, release, or operational control.

## Objective

Demonstrate one complete instrumented-evidence cycle for a safe synthetic
12--24 V DC microgrid and power-measurement scenario: admit a bounded
measurement requirement and method, retain synthetic source, load, storage,
topology, meter, and configuration identity, preserve immutable synthetic
voltage and current observations, derive bounded power or energy evidence,
retain one deliberately injected evidence defect, and record a human technical
review.

The first pilot revision is fixture-only. The represented voltage range is
12--24 V DC, but no physical source, supply, battery, converter, load, meter,
relay, contactor, controller, gateway, or network service is energized or
operated.

## Bounded scope

The pilot contains:

- one synthetic measurement requirement for a represented 12--24 V DC system;
- one admitted open method or instructor-authored method;
- one deterministic synthetic topology with source, load, optional storage,
  branch, and meter identities;
- one immutable generation of synthetic voltage, current, and timestamp or
  sample-index observations;
- one declared sign convention and quantity-role mapping;
- one deterministic power, energy, balance, or measurement-quality derivation;
- one deliberately injected missing, conflicting, stale, or invalid evidence
  condition;
- one bounded human review question and disposition; and
- one portable evidence package that can be verified without a live service.

The preferred first scenario represents a nominal 12 V or 24 V DC source,
one bounded load, and read-only measurement points. Storage may be represented
only as a synthetic identity and declared observation source; no charging,
discharging, battery-management, thermal, or protection behavior is commanded
or operationally modeled.

## Exclusions

The pilot does not include:

- mains voltage, utility interconnection, grid tie, export, or synchronization;
- physical switching, dispatch, setpoint changes, actuator commands, or remote
  control;
- protection settings, relay logic, trip behavior, interlocks, fault clearing,
  emergency shutdown, or safety-instrumented functions;
- inverter, converter, charger, battery-management, generator, or load-bank
  operation;
- physical meter, sensor, data-acquisition, PLC, HMI, or gateway operation;
- SCADA-stack development or adoption;
- live Modbus TCP, MQTT, OPC UA, or other telemetry services;
- hardware-in-the-loop, field deployment, or Raspberry Pi deployment;
- inference, model-provider calls, autonomous diagnosis, or Internet search;
- electricity-market, dispatch, reliability, compliance, protection,
  electrical-safety, or operational authority;
- customer, utility, facility, or protected operational data; or
- public release of private run evidence.

## Owner-routing record

| Owner | Routing disposition | Pilot responsibility |
|---|---|---|
| `projectkoios` | Accepted current owner | Use case, pilot definition, cross-repository architecture, and authoritative task document |
| `projectkoios-power` / `projectkoios.power` | Accepted local-only domain owner and documentation scaffold at revision `c7745774f4e0f2e16cd536201ea150b0a1c1d9f4`; no remote or implementation | Power-domain synthetic source, load, storage, topology, meter, and configuration identities; power-evidence specializations; declared defect fixtures; domain output and evaluation schemas; domain conformance; explicit scientific limitations |
| `projectkoios-physkit` / `projectkoios.physkit` | Preserved reusable owner; exact pilot work requires owner acceptance | Generic units and quantities, electrical and physical mathematics, calibration and uncertainty mathematics, numerical integration, and generic visualization |
| `projectkoios-simulations` / `projectkoios.simulations` | Preserved reusable owner; exact pilot work requires owner acceptance | Generic simulation abstractions, simulator-neutral configuration and result identity, and separately governed provider integrations |
| `projectkoios-applications` / `projectkoios.applications` | Preserved composition owner; exact pilot work requires owner acceptance | Cross-capability pilot composition, policy, recipes, review questions, and application outcomes |
| References, Ingestion, and Search owners | Preserved evidence-owner boundaries; exact pilot work requires owner acceptance | Source and citation identity, canonical admitted evidence, immutable observation and derivation evidence, and retrieval over admitted evidence |
| `projectkoios-workflow` | Preserved owner boundary; no workflow execution is authorized | Generic plans, runtime state, history, replay, reconciliation, and effect semantics |
| `projectkoios-api` and `projectkoios-web` | Preserved interface owners; no interface implementation is authorized | Bounded interfaces after exact owner acceptance |
| Inference owner | Separate and unused by this pilot revision | No inference request, response, transport, or evaluation is part of the first pilot |
| Deployment owner | Separate and unused by this pilot revision | No physical, network, gateway, or service deployment is part of the first pilot |
| Technical reviewer | External human role; assignment remains required before any later run | Method, sign convention, quantity roles, derivation correspondence, limitations, and bounded interpretation |
| Electrical-safety or operational authority | External human roles outside this fixture-only revision | Required for any separately revised physical apparatus or operational context; never assigned to software by this pilot |

The local-only Power owner and exact documentation scaffold revision are
accepted for this architecture slice, but the record grants no remote-creation,
implementation, adoption, or execution authority. The owner is justified
because the reusable domain meaning of synthetic power-system identities,
power-measurement evidence specializations, declared domain defects, bounded
outputs, evaluations, and scientific limitations is otherwise unowned. Those
concerns do not belong in the mothership, generic PhysKit, generic Simulations,
or Applications composition.

Applications may compose Power with generic PhysKit, Simulations, and evidence
contracts. Power may depend narrowly on accepted generic PhysKit and evidence
contracts and may reference accepted generic simulator identities. PhysKit,
Simulations, and generic evidence owners must not import Power. Power must not
import Applications or absorb application composition.

Power does not own a simulator implementation, telemetry protocol transport,
SCADA or HMI product, PLC runtime, workflow execution, API, Web UI, inference,
deployment, credentials, private storage, equipment control, protection,
dispatch, electrical-safety authority, compliance authority, operational
authority, or scientific acceptance.

## Candidate external reference stack

No external stack is adopted or executed by this pilot definition. A later
separately authorized architecture review may evaluate:

- a power/process simulator such as pandapower or GridLAB-D;
- optional mosaik orchestration;
- bounded read-only telemetry projections shaped like Modbus TCP, MQTT, or
  OPC UA; and
- a local/offline read-only presentation candidate such as FUXA or Rapid SCADA.

Each candidate requires an exact version, license, security, dependency,
protocol-role, and maintenance review. The first fixture-only revision does not
start any candidate, contact a network endpoint, or claim that a candidate is
appropriate for DC microgrid science. Project Koios observes and exports
evidence only; it does not build a SCADA stack.

OpenPLC is excluded from the first pilot because PLC and control semantics are
outside the read-only evidence boundary. MiniCPS and Conpot are security
research or honeypot candidates rather than primary power-process simulators
for this pilot. These classifications are routing constraints, not adoption or
rejection decisions for future independently reviewed work.

## Input classes

### Public inputs

- this use case and pilot definition;
- deterministic synthetic requirement and method fixtures;
- synthetic source, load, storage, topology, meter, and configuration
  declarations;
- deterministic voltage, current, timestamp, and quality-flag vectors;
- schemas, declared defect fixtures, and conformance expectations;
- public software and method identities used only as documentary candidates;
  and
- explicit scientific and authority limitations.

### Private or deployment-owned inputs

None are required for the fixture-only revision. A later separately authorized
run may require private reviewer identity, local configuration, or private run
evidence, but those materials must remain outside public repositories.

Public records must not contain private paths, credentials, customer or utility
data, facility topology, live endpoint addresses, operational setpoints,
protection settings, secrets, or private run evidence.

## Evidence shape

The intended fixture-only evidence flow is:

```text
synthetic 12--24 V DC requirement and method
             ↓
synthetic topology and meter declarations
             ↓
immutable voltage/current observation fixture
             ↓
deterministic generic-math derivation
             ↓
power-domain evidence link and declared limitation
             ↓
human technical review
             ↓
offline-verifiable evidence package
```

There is no live simulator, telemetry service, inference worker, controller, or
deployment in this revision.

## Required readiness evidence

Before any later synthetic execution beyond static fixture verification, the
pilot owner records:

1. accepted Power, PhysKit, Simulations, evidence, Applications, and review
   ownership for the exact work;
2. exact synthetic requirement, method, topology, and fixture rights;
3. source, load, storage, branch, meter, configuration, software, and
   environment identities;
4. declared voltage range, current bounds, sign conventions, quantity roles,
   units, timestamps or sample indices, and quality flags;
5. immutable raw-observation behavior and correction rules;
6. exact generic mathematics, parameters, uncertainty assumptions, and output
   identities;
7. declared missing, conflicting, stale, or invalid evidence behavior;
8. confirmation that no physical equipment, live endpoint, controller,
   inference service, or deployment is involved;
9. exact candidate-stack version, license, security, and role review if any
   candidate is introduced in a later revision;
10. bounded review roles and non-authoritative outcomes; and
11. stop conditions.

If readiness is incomplete, the pilot remains documentation-only.

## Procedure

### Phase 0: Freeze the pilot revision

1. Record repository, task, contract, fixture, and method revisions.
2. Select a represented nominal voltage of 12 V or 24 V DC.
3. Freeze the measurement question, topology, quantity roles, sign convention,
   bounds, metrics, and stop conditions.
4. Record all unresolved owner and contract dependencies.
5. Confirm that the revision grants no hardware, network, inference,
   deployment, control, protection, dispatch, or operational authority.

### Phase 1: Admit the requirement and method

1. Define one synthetic measurement requirement, such as retaining source and
   load power correspondence for a bounded teaching fixture.
2. Admit one open or instructor-authored method with exact identity and locator.
3. Record represented voltage, current, power, energy, sampling, and review
   roles without claiming scientific or compliance sufficiency.
4. Preserve missing or conflicting method evidence as a visible gap.

### Phase 2: Establish synthetic power identities

1. Create stable identities for synthetic source, load, optional storage,
   branch, topology, meter, simulator or fixture generator, and configuration.
2. Distinguish identity revisions from mutable labels and file paths.
3. Record topology and meter-placement relationships without executable
   endpoints or commands.
4. Confirm that no identity refers to a real facility, customer, device
   address, or operational asset.

### Phase 3: Capture synthetic observations

1. Produce deterministic voltage, current, timestamp or sample-index, unit, and
   quality-flag vectors.
2. Retain the raw fixture generation unchanged.
3. Inject one declared defect, such as:

   - missing calibration or unit binding;
   - stale or non-monotonic sample time;
   - source/load sign-convention conflict;
   - topology revision mismatch;
   - missing interval;
   - duplicate sample; or
   - invalid nonfinite or out-of-bound value.

4. Preserve the original fixture and defect identity.
5. Do not silently repair, interpolate, rescale, or reinterpret observations.

### Phase 4: Derive bounded power evidence

1. Produce one declared power, energy, balance, or measurement-quality artifact
   through accepted generic PhysKit mathematics.
2. Record exact algorithm or relation, software, parameters, units,
   conventions, exclusions, inputs, and output hashes.
3. Keep raw observations distinct from derived artifacts and review outcomes.
4. Reproduce the deterministic artifact or record a bounded difference.
5. State limitations: synthetic inputs do not validate a physical model,
   device, microgrid, control strategy, protection scheme, or operating plan.

### Phase 5: Conduct human review

1. Present one bounded question linking requirement, method, topology, meter,
   raw observations, derivation, and defect evidence.
2. The technical reviewer may confirm correspondence, request correction,
   defer, or reject.
3. Confirmation records only the bounded reviewed meaning.
4. Original observations and derivations remain unchanged.
5. The review does not establish electrical safety, compliance, protection,
   reliability, dispatch, operational fitness, or permission to act.

### Phase 6: Export and verify

1. Export requirement, method, identity, observation, derivation, defect, and
   review identities.
2. Verify package hashes without a hosted service.
3. Reconstruct the package in a disposable environment without starting a
   simulator, protocol server, HMI, controller, inference service, or device.
4. Reproduce deterministic derivations or record bounded differences.
5. Confirm that no private path, credential, live endpoint, facility data,
   command, setpoint, protection setting, or operational record entered public
   artifacts.

## Metrics

The pilot records:

- identity and revision completeness;
- topology and meter-binding completeness;
- unit, quantity-role, and sign-convention validation;
- immutable raw-observation retention and hash verification;
- deterministic derivation reproducibility;
- declared-defect detection;
- visible missing, stale, conflicting, or invalid evidence behavior;
- human-review completion;
- evidence-package verification; and
- absence of hardware, network-service, inference, deployment, control,
  protection, dispatch, and protected-disposition effects.

These metrics establish only fixture and evidence-system behavior. They do not
establish physical microgrid fidelity, instrument accuracy, control quality,
protection adequacy, reliability, safety, or operational validity.

## Acceptance evidence

A pilot revision may be technically accepted when reviewers verify that:

1. the entire revision used deterministic synthetic fixture data;
2. the represented voltage remained within the declared 12--24 V DC range;
3. exact topology, meter, configuration, quantity-role, unit, and sign
   conventions were retained;
4. raw observations remained immutable;
5. the deterministic artifact was reproducible within declared identity
   semantics;
6. the injected defect remained visible and affected review appropriately;
7. the human disposition remained append-only and bounded;
8. the exported package verified offline;
9. no candidate external stack was adopted or executed without its own review;
   and
10. no hardware, mains, grid tie, telemetry service, SCADA/PLC command,
    switching, dispatch, protection, inference, deployment, compliance, or
    operational authority was exercised.

## Stop conditions

Stop the pilot immediately if:

- a physical source, battery, supply, converter, load, meter, relay, controller,
  PLC, HMI, gateway, or network service would be energized or operated;
- mains, grid tie, switching, dispatch, protection, interlock, or control logic
  enters scope;
- a live endpoint, command, setpoint, credential, or facility identifier enters
  an artifact;
- evidence identity or raw observations cannot be preserved;
- observations are silently corrected, interpolated, rescaled, or reinterpreted;
- an external simulator, SCADA/HMI, protocol service, inference service, or
  deployment is started without a new revision and separate authorization;
- private or protected content is routed to a public artifact;
- a software output is presented as safety, compliance, protection,
  reliability, dispatch, or operational authority;
- required human review is bypassed; or
- restoration or integrity verification fails.

## Completion meaning

Completing this pilot demonstrates that Project Koios can connect a bounded
synthetic low-voltage DC power-measurement scenario to traceable topology,
meter, observation, deterministic derivation, defect, and human-review
evidence.

It does not establish:

- physical microgrid, source, storage, load, meter, converter, or controller
  performance;
- electrical safety or code compliance;
- calibration or measurement validity for operational use;
- energy balance or model validity beyond the synthetic fixture;
- protection, reliability, dispatch, or control adequacy;
- SCADA, PLC, HMI, protocol, cybersecurity, or deployment suitability;
- utility, facility, customer, regulatory, or external acceptance;
- permission to energize hardware, connect to mains or a grid, issue commands,
  deploy software, use inference, publish results, or make an operational
  decision.
