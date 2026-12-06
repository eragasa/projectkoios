<!-- Generated from specs/json/tasks/development/task-specialization/index.json. -->

# Incubate and return the complete Task family

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/development/task-specialization/index.json`](../../../../specs/json/tasks/development/task-specialization/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/development/task-specialization/index.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.development-task-specialization`
- Document version: `0.4.0`
- Status: **Draft**
- Source SHA-256: `f1e35b4fda0a594ff0962273a2d3202512dfa58c70d0b4908dee4b37d6077ff4`

## Purpose

Coordinate compatibility-preserving temporary incubation of the complete Task-family vertical slice as the standalone projectkoios-tasks distribution under the exact Bootstrap plan at https://github.com/eragasa/projectkoios-bootstrap.git revision 145d12b4c6e1d4b7d3793e78ea9b77baee40cbe9, authoritative path specs/json/tasks/pi-agent-console-mvp.json, document projectkoios.tasks.pi-agent-console-mvp, task migrate-task-family-to-bootstrap, followed by stabilization and a separately authorized return of the complete projectkoios.tasks vertical slice to the mothership without overlapping providers.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.development-task-specialization#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `task-document-schema` | specs/json/tasks/schema/v0/schema.json | `395241e4dcf85f8d8fe1329d38046dddc8c1710991832f1a2f39652e1bf3c2a8` | 6891 |
| `task-architecture` | specs/json/architecture/projectkoios/tasks/index.json | `9a83cbb6c59a9152e0309a1409caf5b40b8296e8cf96268f690f43bdbf5d0d99` | 8044 |
| `task-semantics` | src/python/projectkoios/tasks/docs/index.py | `69a64055a5973613139a09945e1621f49ac4cf79b70aaa0a37b85d66bf2b4f00` | 46313 |
| `task-validator` | src/python/projectkoios/tasks/docs/validator.py | `473d33e3df304eb1839a3f16c27dc4fea183afcbf7e14b1b9b84ff76ac4669e3` | 5117 |
| `python-code-policy` | specs/json/policy/python/code.json | `1bc5ea7ea1196240b7734d37d1e99261d349ecf073592b6dbcc23cffc1158780` | 99087 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `f88b31f7bc32a01f58621137b78b1127008cd469d3c9470d1ed8946af2e429ed` | 28059 |
| `continuity-and-authorization-policy` | specs/json/policy/tasks/continuity-and-handoff.json | `20dd5223b59ca2fdde8a86ae2c9a87bef023069a6d5b568d386fde5bb90fb8a8` | 17104 |
| `product-architecture` | specs/json/architecture/_system/product/index.json | `fecf9143525adb476b929c1c6c08a44cffc299482416ec1bea7817cf80dfab91` | 4393 |

## Tasks

### `coordinate-task-family-transition` — Coordinate Task-family incubation and return

Preserve current compatibility while coordinating temporary standalone incubation, a versioned provider cutover, stabilization, and the complete Task-family return to the mothership.

- Value: `task-family-transition-integrity`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-architecture` (Task-family incubation, cutover, and mothership-return architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Current mothership Tasks schema, combined DevelopmentTask semantics, validators, renderers, fixtures, and Python and TypeScript compatibility surfaces.
- Bootstrap incubation: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision 145d12b4c6e1d4b7d3793e78ea9b77baee40cbe9, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id migrate-task-family-to-bootstrap.

#### Outputs

- Reviewed Task-family incubation, cutover, stabilization, and mothership-return plan.

#### Changes

- Review the temporary incubation and intended final mothership ownership route before implementation.
- Define the generic Task contract from current evidence and prove one-way temporary package dependencies.
- Preserve current Python and TypeScript surfaces until an explicit versioned cutover prevents overlapping providers.
- Establish shared fixtures and conformance, deterministic schema and source migration, and one stable `projectkoios.tasks` API.
- Incubate the standalone `projectkoios-tasks` distribution in Bootstrap without Bootstrap runtime dependencies.
- Apply the versioned cutover to known first-party consumers as encountered; publish migration guidance for unknown external consumers.
- Stabilize the standalone API and schema, then return the complete vertical slice to the mothership under separate transfer authorization and retire the temporary distribution.

#### Acceptance

- The exact Bootstrap incubation route remains repository-, revision-, path-, document-, and task-specific.
- Consumers use `projectkoios.tasks` and never import `projectkoios.bootstrap` for task semantics.
- No supported environment installs overlapping old mothership and standalone providers for `projectkoios.tasks`.
- Unknown external consumers do not block a versioned breaking cutover and can follow published migration documentation.
- Stable API and schema, deterministic rendering and migration, complete fixtures and conformance, no Bootstrap runtime dependencies, accepted mothership architecture, and separate transfer authorization gate the return.
- The intended final owner is the mothership, and the complete vertical slice returns without a permanent split API or parallel provider.
- This planning revision does not change source, schemas, fixtures, declarations, package exports, imports, pins, or consumers.

#### Non-goals

- Implement or move source in this planning revision.
- Create an exhaustive provider or consumer inventory or owner-attestation gate.
- Create a permanent Bootstrap-owned Task package or permanent mothership `packages/tasks` subproject.
- Add independent TypeScript specialization semantics.
- Treat a published incubation plan as cutover, transfer, release, or retirement authorization.

### `review-task-family-owner-routing` — Review Task-family incubation and final ownership routing

Review the boundary that makes Bootstrap the temporary standalone incubation owner and the mothership the intended final owner of the complete reusable Task-family vertical slice.

- Value: `task-family-owner-routing`
- Estimated size: `small`
- Requirements bindings: `task-architecture` (Task-family incubation, cutover, and mothership-return architecture), `product-architecture` (Product and cross-repository architecture authority), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries)

#### Inputs

- Bootstrap incubation: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision 145d12b4c6e1d4b7d3793e78ea9b77baee40cbe9, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id migrate-task-family-to-bootstrap.
- Current product architecture, repository instructions, and Task ownership architecture.

#### Outputs

- Reviewed temporary-incubation and mothership-return ownership boundary.

#### Changes

- Record Bootstrap ownership as temporary incubation rather than permanent canonical ownership.
- Keep the standalone distribution name `projectkoios-tasks` and the consumer import namespace `projectkoios.tasks`.
- Require the complete source, tests, schemas, validators, renderers, fixtures, and migration evidence to return together to the mothership after stabilization.
- Require separate cross-repository authorization for the return and coordinated versioning that prevents overlapping providers.
- Retain general serialization, generic document foundations, and cross-repository architecture authority in the mothership throughout incubation.

#### Acceptance

- Exactly one active provider supplies `projectkoios.tasks` in each supported versioned environment.
- The temporary distribution does not expose task semantics through `projectkoios.bootstrap`.
- The intended end state is the complete Task package in the mothership canonical layout and retirement of the temporary distribution.
- The routing avoids permanent split base and specialization APIs and avoids permanent duplicate providers.

#### Non-goals

- Move source before routing is reviewed.
- Transfer unrelated document families or product architecture.
- Create a permanent mothership subproject unless repository tooling requires it.
- Treat owner-route review as implementation, cutover, return, or publication authorization.

### `prove-task-family-dependency-direction` — Prove one-way temporary Task-package dependencies

Define and verify a temporary standalone package topology that depends only on stable lower-level foundations, imports no Bootstrap runtime code, and permits a versioned single-provider cutover and later mothership return.

- Value: `task-family-dependency-integrity`
- Estimated size: `medium`
- Requirements bindings: `task-architecture` (Task-family incubation, cutover, and mothership-return architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed temporary-incubation and mothership-return ownership boundary.

#### Outputs

- Reviewed one-way temporary-package dependency and no-overlapping-provider proof.

#### Changes

- Map Python package, serialization, generic document, schema, renderer, and test dependencies required by the standalone distribution.
- Prove that `projectkoios-tasks` imports no `projectkoios.bootstrap`, FastAPI, Pi, browser, apartment, Git-mutation, or application-runtime modules.
- Define how stable lower-level foundations are consumed without exposing a second Task API or installing overlapping `projectkoios.tasks` providers.
- Verify that the final source transfer back into the mothership removes the temporary distribution dependency rather than reversing a package cycle.

#### Acceptance

- No Python or package dependency cycle exists during incubation or after return.
- Consumers import the complete family from one `projectkoios.tasks` provider in each supported environment.
- Bootstrap runtime code is not a dependency of reusable Task semantics.
- The topology supports retirement of the temporary distribution after the complete source transfer.

#### Non-goals

- Implement package moves.
- Permit a permanent split Task API.
- Permit simultaneous supported installations of two distributions that provide `projectkoios.tasks`.
- Treat diagram review alone as import proof.

### `define-generic-task-contract` — Define the generic Task contract

Define harness-independent generic Task fields, invariants, graph semantics, and deterministic extraction mapping from the current combined DevelopmentTask compatibility baseline without adding a temporary mothership public implementation.

- Value: `generic-task-contract`
- Estimated size: `medium`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Reviewed temporary-incubation and mothership-return ownership boundary.
- Reviewed one-way temporary-package dependency and no-overlapping-provider proof.
- Current combined DevelopmentTask semantics and accepted specialization requirements.

#### Outputs

- Reviewed generic Task contract, invariants, and deterministic extraction mapping.

#### Changes

- Identify domain-neutral Task identity, inputs, outputs, source bindings, decomposition, dependency, and collection semantics in the current combined model.
- Define exact invariants, schema intent, fixture cases, and deterministic mapping from combined DevelopmentTask records to the future generic Task representation.
- Keep development-phase, review-gate, ArchitectureTask, and ImplementationTask semantics outside the generic contract.
- Bind the contract to exact compatibility evidence for direct implementation in the standalone incubation package and later intact transfer back to the mothership.

#### Acceptance

- The contract is harness-independent and contains no FastAPI, Pi, Git, browser, apartment, Bootstrap-runtime, or development-phase assumptions.
- Generic Task is implemented directly alongside its specializations in the standalone package and returns with them to the mothership.
- No new mothership generic Task source, package, import surface, or public export is created before the versioned cutover.
- No current compatibility export is removed or redirected by contract definition alone.

#### Non-goals

- Implement generic Task in the mothership during contract definition.
- Publish a split Task API.
- Implement standalone source in this contract task.
- Retire the current combined DevelopmentTask.

### `preserve-current-task-family-compatibility` — Preserve current surfaces until the versioned provider cutover

Define continued support for current mothership Python and TypeScript Task surfaces until an explicit versioned cutover moves the `projectkoios.tasks` provider to the standalone distribution.

- Value: `task-family-compatibility`
- Estimated size: `medium`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries)

#### Inputs

- Current mothership Python and TypeScript Task surfaces and known first-party compatibility evidence.

#### Outputs

- Reviewed versioned compatibility and provider-cutover plan for current Python and TypeScript Task surfaces.

#### Changes

- Freeze the current combined DevelopmentTask and TypeScript package surfaces as migration inputs.
- Define the release boundary at which the compatible mothership distribution stops providing `projectkoios.tasks` and the standalone distribution begins providing it.
- Preserve current schemas, validators, renderers, fixtures, declarations, exports, and wire behavior until that cutover.
- Document the breaking version and migration path for unknown external consumers without requiring exhaustive discovery or attestations.
- Prohibit new independent TypeScript specialization semantics during incubation.

#### Acceptance

- Existing authoritative JSON continues to validate and render identically before explicit schema migration.
- No supported environment installs both old mothership and standalone providers for `projectkoios.tasks`.
- Known first-party consumers encountered during implementation receive versioned migration treatment.
- Unknown external consumers are an accepted versioned breaking-change risk rather than a cutover blocker.

#### Non-goals

- Build an exhaustive consumer registry.
- Add new TypeScript Task-family design.
- Remove or rename exports before the explicit cutover.
- Change canonical wire bytes without a reviewed migration.

### `establish-task-family-fixture-parity` — Establish shared Task-family fixture and conformance parity

Prove schema, semantic, graph, rendering, migration, and cutover behavior across current surfaces, the standalone incubation candidate, and the returning mothership package.

- Value: `task-family-parity`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Reviewed generic Task contract, invariants, and deterministic extraction mapping.
- Reviewed versioned compatibility and provider-cutover plan for current Python and TypeScript Task surfaces.

#### Outputs

- Reviewed shared fixture and conformance evidence for current, incubated, and returning Task-family behavior.

#### Changes

- Define language-independent fixtures for generic and specialized records, bindings, graph relations, validation failures, deterministic rendering, schema migration, and provider-cutover cases.
- Compare canonical mappings, schema outcomes, graph invariants, rendered output, and compatibility wire behavior.
- Bind conformance results to exact mothership, standalone package, fixture, and schema revisions.
- Keep fixtures and tests transferable with the complete vertical slice when it returns to the mothership.

#### Acceptance

- Shared fixtures prove required semantics rather than only type shape.
- Negative fixtures cover duplicate identities, unresolved references, cycles, malformed version or migration descriptors, stale source evidence, and overlapping-provider configurations.
- Deterministic rendering and migration outcomes match reviewed expectations.
- Parity gaps block cutover or return until resolved.

#### Non-goals

- Treat conformance parity as transfer or release authorization.
- Require new TypeScript specialization semantics.
- Reconstruct authoritative JSON from Markdown.

### `define-deterministic-task-family-migration` — Define deterministic Task-family schema, source, cutover, and return migration

Define deterministic migration from current combined mothership documents into the standalone Task family and the later complete source transfer back into the mothership without changing the `projectkoios.tasks` import namespace.

- Value: `task-family-deterministic-migration`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-architecture` (Task-family incubation, cutover, and mothership-return architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Reviewed one-way temporary-package dependency and no-overlapping-provider proof.
- Reviewed generic Task contract, invariants, and deterministic extraction mapping.
- Reviewed versioned compatibility and provider-cutover plan for current Python and TypeScript Task surfaces.
- Reviewed shared fixture and conformance evidence for current, incubated, and returning Task-family behavior.

#### Outputs

- Reviewed deterministic Task-family schema, source, cutover, and return migration contract.

#### Changes

- Define field ownership and deterministic conversion from combined DevelopmentTask documents to generic and specialized records.
- Preserve authoritative JSON identity, source order, exact evidence, graph meaning, and generated-output derivation.
- Define schema versions, idempotence, failure behavior, rollback boundaries, and the package-version cutover that prevents overlapping providers.
- Define the complete return mapping for source, tests, schemas, validators, renderers, fixtures, conformance coverage, and migration evidence into mothership canonical locations.
- Keep generated Markdown derived and never reconstruct authoritative JSON from it.

#### Acceptance

- Equivalent inputs produce deterministic outputs and repeated migration is controlled explicitly.
- The cutover contract identifies mutually exclusive old-mothership and standalone provider versions.
- The return transfers the reviewed vertical slice rather than redesigning or reconstructing it.
- The stable consumer import namespace remains `projectkoios.tasks` throughout.

#### Non-goals

- Execute migration in this planning task.
- Discard source evidence or graph semantics.
- Retain parallel canonical models or providers after a completed cutover.
- Create a permanent mothership `packages/tasks` subproject without a tooling requirement.

### `incubate-standalone-task-family` — Incubate the standalone Task-family distribution

Implement the exact published Bootstrap task as the temporary standalone `projectkoios-tasks` distribution with one stable `projectkoios.tasks` API and no Bootstrap runtime dependency.

- Value: `standalone-task-family-incubation`
- Estimated size: `large`
- Requirements bindings: `task-architecture` (Task-family incubation, cutover, and mothership-return architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed temporary-incubation and mothership-return ownership boundary.
- Reviewed generic Task contract, invariants, and deterministic extraction mapping.
- Reviewed shared fixture and conformance evidence for current, incubated, and returning Task-family behavior.
- Reviewed deterministic Task-family schema, source, cutover, and return migration contract.
- Bootstrap incubation: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision 145d12b4c6e1d4b7d3793e78ea9b77baee40cbe9, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id migrate-task-family-to-bootstrap.

#### Outputs

- Reviewed standalone projectkoios-tasks incubation candidate with one stable projectkoios.tasks API.

#### Changes

- Create the standalone Python distribution in Bootstrap with source package `projectkoios.tasks`; consumers never import `projectkoios.bootstrap`.
- Implement Task, DevelopmentTask, ArchitectureTask, ImplementationTask, bindings, graph primitives, schemas, validation, deterministic rendering, fixtures, conformance tests, and migration support.
- Use only reviewed one-way stable foundation dependencies and keep the package independent of Bootstrap application-runtime modules.
- Publish the versioned provider-cutover contract and migration guide without requiring exhaustive external consumer discovery.
- Keep the full incubation tree organized for later complete transfer back to the mothership.

#### Acceptance

- Consumers install `projectkoios-tasks` and import the complete family only from `projectkoios.tasks`.
- The distribution imports no `projectkoios.bootstrap`, FastAPI, Pi, browser, apartment, Git-mutation, or application-server modules.
- Shared fixtures, deterministic rendering, schema migration, and no-overlap tests pass at exact revisions.
- The implementation is one transferable vertical slice rather than a permanent Bootstrap-specific fork.

#### Non-goals

- Make Bootstrap the permanent Task-family owner.
- Expose task semantics through `projectkoios.bootstrap`.
- Retire current mothership compatibility surfaces before the versioned cutover.
- Create a second simultaneously supported canonical provider.

### `apply-versioned-task-family-cutover` — Apply the versioned Task-family provider cutover

Move known first-party consumers encountered during implementation to the standalone `projectkoios-tasks` provider while documenting the breaking version for unknown external consumers and preventing overlapping providers.

- Value: `task-family-versioned-cutover`
- Estimated size: `large`
- Requirements bindings: `task-architecture` (Task-family incubation, cutover, and mothership-return architecture), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed standalone projectkoios-tasks incubation candidate with one stable projectkoios.tasks API.
- Reviewed versioned compatibility and provider-cutover plan for current Python and TypeScript Task surfaces.
- Reviewed deterministic Task-family schema, source, cutover, and return migration contract.

#### Outputs

- Reviewed versioned provider cutover and known first-party migration evidence.

#### Changes

- Coordinate mutually exclusive mothership and standalone package versions so supported environments contain one `projectkoios.tasks` provider.
- Update known first-party imports, pins, lockfiles, schemas, generated types, fixtures, and wire assumptions under each owner repository as encountered and authorized.
- Run applicable consumer-specific Python, browser, Node, package, and exact-Git checks.
- Publish versioned migration documentation for unknown external consumers without requiring exhaustive discovery or owner attestations.

#### Acceptance

- Known first-party consumers touched by the cutover import `projectkoios.tasks` from the standalone distribution and pass their applicable checks.
- No supported environment installs both distributions while both provide `projectkoios.tasks`.
- Unknown external consumers are handled by the documented breaking version and do not block publication.
- No consumer imports `projectkoios.bootstrap` for Task-family semantics.

#### Non-goals

- Build an exhaustive consumer inventory.
- Bulk-edit first-party repositories without owner authorization.
- Guarantee compatibility for unknown consumers outside the published versioned migration contract.
- Treat one smoke test as complete package conformance.

### `stabilize-incubated-task-family` — Stabilize the incubated Task family for graduation

Establish that the standalone package has stable API and schema contracts, deterministic behavior, complete conformance evidence, accepted mothership architecture, and no Bootstrap runtime dependencies before any source return.

- Value: `task-family-graduation-readiness`
- Estimated size: `large`
- Requirements bindings: `task-architecture` (Temporary incubation, graduation gates, and final mothership ownership), `task-semantics` (Current Task semantics and complete vertical-slice boundary), `python-testing-policy` (Mapped conformance and transfer evidence requirements), `product-architecture` (Mothership architecture authority for the returning package)

#### Inputs

- Reviewed temporary-incubation and mothership-return ownership boundary.
- Reviewed standalone projectkoios-tasks incubation candidate with one stable projectkoios.tasks API.
- Reviewed versioned provider cutover and known first-party migration evidence.
- Reviewed shared fixture and conformance evidence for current, incubated, and returning Task-family behavior.
- Reviewed deterministic Task-family schema, source, cutover, and return migration contract.

#### Outputs

- Reviewed standalone Task-family stabilization and mothership-graduation evidence.

#### Changes

- Review API and schema stability across the supported incubation versions.
- Complete deterministic rendering, schema/source migration, graph, fixture, and conformance evidence.
- Verify the standalone source imports no Bootstrap runtime modules and is ready to move as one complete vertical slice.
- Review the target mothership canonical source, test, schema, fixture, and documentation locations without creating a permanent subproject by default.
- Verify the final return release can retire the temporary distribution without overlapping providers.

#### Acceptance

- API and schema contracts are stable enough for reviewed graduation.
- Rendering and migration are deterministic and complete fixture and conformance suites pass.
- No `projectkoios.bootstrap` or application-runtime dependency remains.
- Mothership architecture accepts the complete return layout.
- A coordinated no-overlap release and separate cross-repository transfer authorization are available before return.

#### Non-goals

- Move source during stabilization review.
- Treat elapsed incubation time as stability evidence.
- Keep Bootstrap-specific runtime adapters in the returning package.
- Infer transfer authorization from passing tests.

### `return-task-family-to-mothership` — Return the complete Task family to the mothership

Under separate cross-repository authorization, move the complete stabilized `projectkoios.tasks` vertical slice into the mothership canonical layout, preserve its import namespace, and retire the temporary `projectkoios-tasks` distribution without overlapping providers.

- Value: `task-family-mothership-return`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-architecture` (Task-family incubation, cutover, and mothership-return architecture), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed temporary-incubation and mothership-return ownership boundary.
- Reviewed standalone Task-family stabilization and mothership-graduation evidence.
- Reviewed deterministic Task-family schema, source, cutover, and return migration contract.
- Reviewed versioned provider cutover and known first-party migration evidence.

#### Outputs

- Reviewed separately authorized return of the complete projectkoios.tasks vertical slice to the mothership and retirement of the temporary distribution.

#### Changes

- Transfer the complete `projectkoios.tasks` source package, tests, schemas, validators, renderers, fixtures, conformance coverage, and migration evidence into the mothership canonical source, test, and specification layout.
- Preserve `projectkoios.tasks` imports and do not redesign the stable API during transfer.
- Use a separately authorized coordinated package release so the returning mothership provider replaces, rather than overlaps, the temporary standalone provider.
- Retire the temporary `projectkoios-tasks` distribution and remove incubation-only ownership and packaging after return checks pass.
- Use the normal mothership layout rather than a permanent `packages/tasks` subproject unless repository tooling strictly requires one.

#### Acceptance

- Separate cross-repository transfer authorization exists.
- The complete reviewed vertical slice, not a partial or reconstructed subset, is present in the mothership.
- API, schema, rendering, migration, fixture, and conformance checks pass from mothership canonical locations.
- No supported environment contains overlapping standalone and mothership providers for `projectkoios.tasks`.
- The temporary distribution is retired and the mothership is the sole intended canonical owner.

#### Non-goals

- Perform the return in this planning revision.
- Move only source while leaving schemas, tests, fixtures, renderers, or migration evidence behind.
- Create a permanent split ownership or parallel provider.
- Create a permanent mothership Task subproject without a strict tooling requirement.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `coordinate-task-family-transition` | `review-task-family-owner-routing` | Establishes temporary incubation and final mothership ownership before implementation. |
| `coordinate-task-family-transition` | `prove-task-family-dependency-direction` | Proves one-way temporary package topology and mutually exclusive providers. |
| `coordinate-task-family-transition` | `define-generic-task-contract` | Defines generic Task semantics and extraction mapping without a temporary mothership API. |
| `coordinate-task-family-transition` | `preserve-current-task-family-compatibility` | Keeps current surfaces supported until the explicit provider cutover. |
| `coordinate-task-family-transition` | `establish-task-family-fixture-parity` | Provides transferable fixtures and conformance evidence. |
| `coordinate-task-family-transition` | `define-deterministic-task-family-migration` | Defines deterministic schema, source, cutover, and return migration. |
| `coordinate-task-family-transition` | `incubate-standalone-task-family` | Implements the temporary standalone distribution under the stable import namespace. |
| `coordinate-task-family-transition` | `apply-versioned-task-family-cutover` | Applies the mutually exclusive provider cutover to known first-party consumers as encountered. |
| `coordinate-task-family-transition` | `stabilize-incubated-task-family` | Establishes graduation readiness before source return. |
| `coordinate-task-family-transition` | `return-task-family-to-mothership` | Returns the complete vertical slice and retires the temporary distribution under separate authorization. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `review-task-family-owner-routing` | Reviewed temporary-incubation and mothership-return ownership boundary. | `prove-task-family-dependency-direction` | Reviewed temporary-incubation and mothership-return ownership boundary. | Dependency proof follows the reviewed temporary and final ownership route. |
| `review-task-family-owner-routing` | Reviewed temporary-incubation and mothership-return ownership boundary. | `define-generic-task-contract` | Reviewed temporary-incubation and mothership-return ownership boundary. | The contract must fit the standalone incubation and complete return boundary. |
| `prove-task-family-dependency-direction` | Reviewed one-way temporary-package dependency and no-overlapping-provider proof. | `define-generic-task-contract` | Reviewed one-way temporary-package dependency and no-overlapping-provider proof. | The contract must remain compatible with one-way foundations and one active provider. |
| `define-generic-task-contract` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | `establish-task-family-fixture-parity` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | Conformance fixtures derive from reviewed generic semantics. |
| `preserve-current-task-family-compatibility` | Reviewed versioned compatibility and provider-cutover plan for current Python and TypeScript Task surfaces. | `establish-task-family-fixture-parity` | Reviewed versioned compatibility and provider-cutover plan for current Python and TypeScript Task surfaces. | Parity must cover the current surfaces and provider-cutover obligations. |
| `prove-task-family-dependency-direction` | Reviewed one-way temporary-package dependency and no-overlapping-provider proof. | `define-deterministic-task-family-migration` | Reviewed one-way temporary-package dependency and no-overlapping-provider proof. | Migration must preserve the one-way package and single-provider topology. |
| `define-generic-task-contract` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | `define-deterministic-task-family-migration` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | Migration must implement the reviewed Task mapping. |
| `preserve-current-task-family-compatibility` | Reviewed versioned compatibility and provider-cutover plan for current Python and TypeScript Task surfaces. | `define-deterministic-task-family-migration` | Reviewed versioned compatibility and provider-cutover plan for current Python and TypeScript Task surfaces. | Migration must define the breaking version and no-overlap cutover. |
| `establish-task-family-fixture-parity` | Reviewed shared fixture and conformance evidence for current, incubated, and returning Task-family behavior. | `define-deterministic-task-family-migration` | Reviewed shared fixture and conformance evidence for current, incubated, and returning Task-family behavior. | Migration behavior is fixed by shared fixtures and conformance. |
| `review-task-family-owner-routing` | Reviewed temporary-incubation and mothership-return ownership boundary. | `incubate-standalone-task-family` | Reviewed temporary-incubation and mothership-return ownership boundary. | Incubation starts only after temporary and final ownership are explicit. |
| `define-generic-task-contract` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | `incubate-standalone-task-family` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | The standalone package implements the reviewed generic contract. |
| `establish-task-family-fixture-parity` | Reviewed shared fixture and conformance evidence for current, incubated, and returning Task-family behavior. | `incubate-standalone-task-family` | Reviewed shared fixture and conformance evidence for current, incubated, and returning Task-family behavior. | The incubation candidate must satisfy shared conformance. |
| `define-deterministic-task-family-migration` | Reviewed deterministic Task-family schema, source, cutover, and return migration contract. | `incubate-standalone-task-family` | Reviewed deterministic Task-family schema, source, cutover, and return migration contract. | The package implements deterministic schema, source, and cutover migration. |
| `incubate-standalone-task-family` | Reviewed standalone projectkoios-tasks incubation candidate with one stable projectkoios.tasks API. | `apply-versioned-task-family-cutover` | Reviewed standalone projectkoios-tasks incubation candidate with one stable projectkoios.tasks API. | A complete standalone provider is required before the versioned cutover. |
| `preserve-current-task-family-compatibility` | Reviewed versioned compatibility and provider-cutover plan for current Python and TypeScript Task surfaces. | `apply-versioned-task-family-cutover` | Reviewed versioned compatibility and provider-cutover plan for current Python and TypeScript Task surfaces. | Cutover must preserve current behavior until the mutually exclusive release boundary. |
| `define-deterministic-task-family-migration` | Reviewed deterministic Task-family schema, source, cutover, and return migration contract. | `apply-versioned-task-family-cutover` | Reviewed deterministic Task-family schema, source, cutover, and return migration contract. | Consumer changes follow the deterministic versioned migration contract. |
| `review-task-family-owner-routing` | Reviewed temporary-incubation and mothership-return ownership boundary. | `stabilize-incubated-task-family` | Reviewed temporary-incubation and mothership-return ownership boundary. | Graduation review uses the accepted incubation and final ownership boundary. |
| `incubate-standalone-task-family` | Reviewed standalone projectkoios-tasks incubation candidate with one stable projectkoios.tasks API. | `stabilize-incubated-task-family` | Reviewed standalone projectkoios-tasks incubation candidate with one stable projectkoios.tasks API. | Stabilization evaluates the implemented standalone package. |
| `apply-versioned-task-family-cutover` | Reviewed versioned provider cutover and known first-party migration evidence. | `stabilize-incubated-task-family` | Reviewed versioned provider cutover and known first-party migration evidence. | Stabilization includes evidence from the no-overlap provider cutover. |
| `establish-task-family-fixture-parity` | Reviewed shared fixture and conformance evidence for current, incubated, and returning Task-family behavior. | `stabilize-incubated-task-family` | Reviewed shared fixture and conformance evidence for current, incubated, and returning Task-family behavior. | Graduation requires complete fixtures and conformance. |
| `define-deterministic-task-family-migration` | Reviewed deterministic Task-family schema, source, cutover, and return migration contract. | `stabilize-incubated-task-family` | Reviewed deterministic Task-family schema, source, cutover, and return migration contract. | Graduation requires deterministic rendering and migration evidence. |
| `review-task-family-owner-routing` | Reviewed temporary-incubation and mothership-return ownership boundary. | `return-task-family-to-mothership` | Reviewed temporary-incubation and mothership-return ownership boundary. | The return follows the reviewed final mothership ownership route. |
| `stabilize-incubated-task-family` | Reviewed standalone Task-family stabilization and mothership-graduation evidence. | `return-task-family-to-mothership` | Reviewed standalone Task-family stabilization and mothership-graduation evidence. | Only a stable graduation candidate may return. |
| `define-deterministic-task-family-migration` | Reviewed deterministic Task-family schema, source, cutover, and return migration contract. | `return-task-family-to-mothership` | Reviewed deterministic Task-family schema, source, cutover, and return migration contract. | The complete transfer follows the reviewed return mapping. |
| `apply-versioned-task-family-cutover` | Reviewed versioned provider cutover and known first-party migration evidence. | `return-task-family-to-mothership` | Reviewed versioned provider cutover and known first-party migration evidence. | The final release preserves the one-provider version boundary established at cutover. |
