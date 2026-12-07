<!-- Generated from specs/json/tasks/development/task-specialization/index.json. -->

# Complete the Task family in the mothership

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/development/task-specialization/index.json`](../../../../specs/json/tasks/development/task-specialization/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/development/task-specialization/index.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.development-task-specialization`
- Document version: `0.6.0`
- Status: **Draft**
- Source SHA-256: `12988f97cbf2e5d2b377ad755994f2fe8929cdece12b24e878deeed97bc7fd70`

## Purpose

Complete the canonical projectkoios.tasks vertical slice directly and permanently in the mothership while preserving the current schema, combined DevelopmentTask wire contract, and canonical serialization for unchanged mappings. Coordinate Bootstrap through https://github.com/eragasa/projectkoios-bootstrap.git revision 34d5f54f61f9b09e973e93a6304c3bb52f8bb2fb, authoritative path specs/json/tasks/pi-agent-console-mvp.json, document projectkoios.tasks.pi-agent-console-mvp, task integrate-mothership-task-family, while requiring a separately authorized no-migration correction to that Bootstrap plan before integration. Do not create a second distribution, copied semantics, a Task-family schema or document migration, or an exhaustive consumer-inventory gate.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.development-task-specialization#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `task-document-schema` | specs/json/tasks/schema/v0/schema.json | `395241e4dcf85f8d8fe1329d38046dddc8c1710991832f1a2f39652e1bf3c2a8` | 6891 |
| `task-architecture` | specs/json/architecture/projectkoios/tasks/index.json | `5bb57ba7ebe1022336405e593c87c3d32e475aaed20f7ac735048ad62aed7e2b` | 8298 |
| `task-semantics` | src/python/projectkoios/tasks/docs/index.py | `a8a98537bb516a3c9bbe37eae71109c5b2e44b77b074527a0050aac400a02900` | 43809 |
| `task-validator` | src/python/projectkoios/tasks/docs/validator.py | `473d33e3df304eb1839a3f16c27dc4fea183afcbf7e14b1b9b84ff76ac4669e3` | 5117 |
| `python-code-policy` | specs/json/policy/python/code.json | `1bc5ea7ea1196240b7734d37d1e99261d349ecf073592b6dbcc23cffc1158780` | 99087 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `f88b31f7bc32a01f58621137b78b1127008cd469d3c9470d1ed8946af2e429ed` | 28059 |
| `continuity-and-authorization-policy` | specs/json/policy/tasks/continuity-and-handoff.json | `20dd5223b59ca2fdde8a86ae2c9a87bef023069a6d5b568d386fde5bb90fb8a8` | 17104 |
| `product-architecture` | specs/json/architecture/_system/product/index.json | `fecf9143525adb476b929c1c6c08a44cffc299482416ec1bea7817cf80dfab91` | 4393 |

## Tasks

### `coordinate-mothership-task-family-completion` — Coordinate direct Task-family completion in the mothership

Complete the generic and specialized Task-family vertical slice directly in the mothership while preserving versioned compatibility and integrating Bootstrap only as an exact API consumer.

- Value: `task-family-mothership-ownership`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-architecture` (Direct mothership Task-family ownership and completion architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Current mothership Tasks models, schemas, validators, renderers, fixtures, Python and TypeScript compatibility surfaces, and generated documents.
- Bootstrap coordination source: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision 34d5f54f61f9b09e973e93a6304c3bb52f8bb2fb, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id integrate-mothership-task-family; that revision requires a separately authorized no-migration plan correction before integration.

#### Outputs

- Reviewed direct mothership Task-family completion and integration plan.

#### Changes

- Define a YAGNI-bounded generic Task contract from current DevelopmentTask evidence.
- Implement Task, DevelopmentTask, ArchitectureTask, and ImplementationTask directly under the existing `projectkoios.tasks` source and test layout.
- Keep provenance out of generic Task until a demonstrated use case requires it; retain it only where document or specialized compatibility requires it.
- Establish fixtures, conformance, graph invariants, deterministic rendering, and exact compatibility evidence without changing the current schema or combined DevelopmentTask wire shape.
- Keep current Python and TypeScript compatibility surfaces and canonical serialization for unchanged mappings as the continuing contract.
- Integrate Bootstrap through application adapters only after its authoritative plan is separately aligned to the no-migration compatibility contract.

#### Acceptance

- The mothership is the sole implementation and distribution owner for `projectkoios.tasks`.
- No standalone Task distribution, permanent Task subproject, or Bootstrap Task implementation exists.
- Generic Task remains independent of provenance, development phases, FastAPI, Pi, Git, browser, apartment, and application-runtime concerns.
- All four Task classes, validation, rendering, fixtures, and conformance live in canonical mothership locations while authoritative Task documents retain the existing schema and combined DevelopmentTask wire shape.
- Current consumers retain the combined DevelopmentTask compatibility contract and require no Task-family schema or document migration.
- The Bootstrap authoritative integration plan is separately revised to remove its migration prerequisite before integration begins.
- After that correction, Bootstrap imports the exact mothership API through application adapters and owns no copied semantics.

#### Non-goals

- Create a second package or provider.
- Build an exhaustive consumer inventory or owner-attestation registry.
- Move general serialization or generic document foundations out of the mothership.
- Migrate the current Task schema or authoritative Task documents.
- Add unrelated runtime, scheduling, authorization, or mutable task-state behavior.

### `define-generic-task-contract` — Define the YAGNI-bounded generic Task contract

Define the smallest harness-independent Task record justified by current DevelopmentTask evidence and implementable directly in the mothership.

- Value: `generic-task-contract`
- Estimated size: `small`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Current combined DevelopmentTask fields, validation, mappings, graph semantics, and compatibility fixtures.

#### Outputs

- Reviewed YAGNI-bounded generic Task contract and deterministic mapping from current DevelopmentTask evidence.

#### Changes

- Keep task identity, title, objective, inputs, outputs, acceptance, and non-goals in the generic record.
- Keep changes, value, estimate, source provenance, development phase, review gates, and specialization-specific fields outside generic Task.
- Preserve readable semantic identifiers, immutable tuples, unique statements, and non-executable semantics.
- Define deterministic extraction from the common fields of current DevelopmentTask records.

#### Acceptance

- Generic Task contains only demonstrated cross-specialization semantics.
- Source binding or reference records are not generic Task fields.
- Task performs no work, scheduling, authorization, persistence, or readiness inference.
- The mapping is deterministic and current DevelopmentTask records retain all compatibility data.

#### Non-goals

- Predict future workflow fields.
- Generalize source provenance without a demonstrated use case.
- Add ArchitectureTask or ImplementationTask-specific fields to Task.
- Change current wire documents during contract definition.

### `implement-complete-mothership-task-family` — Implement the complete Task family in the mothership

Implement Task, DevelopmentTask, ArchitectureTask, and ImplementationTask directly under canonical projectkoios.tasks modules with one inheritance and mapping model.

- Value: `mothership-task-family-implementation`
- Estimated size: `large`
- Requirements bindings: `task-architecture` (Direct mothership Task-family ownership and completion architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed YAGNI-bounded generic Task contract and deterministic mapping from current DevelopmentTask evidence.
- Current combined DevelopmentTask compatibility behavior and accepted specialization requirements.

#### Outputs

- Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports.

#### Changes

- Add the generic Task DataObjectModel in the existing mothership source tree.
- Make DevelopmentTask preserve its current fields and wire behavior while specializing Task.
- Implement ArchitectureTask and ImplementationTask only with reviewed specialization semantics rather than speculative fields.
- Keep graph primitives, schemas, validators, renderers, and source evidence in their owning Task-family boundaries.
- Add mapped Python tests and owning architecture documentation in the same vertical slices.

#### Acceptance

- All four classes are imported from canonical mothership `projectkoios.tasks` paths.
- Current DevelopmentTask authoritative JSON continues to reconstruct and render unchanged.
- No class imports Bootstrap or application-runtime code.
- Inheritance reflects is-a semantics and does not duplicate generic validation.

#### Non-goals

- Create another distribution.
- Copy Task classes into Bootstrap.
- Add runtime task execution or persistence.
- Invent specialization fields without reviewed evidence.

### `preserve-current-task-family-compatibility` — Preserve current Task-family compatibility

Keep the current Python and TypeScript DevelopmentTask surfaces, schema, combined document wire shape, and canonical serialization for unchanged mappings as the continuing contract while the Python Task class family adds canonical semantic class identities without changing that wire shape.

- Value: `task-family-compatibility`
- Estimated size: `medium`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries)

#### Inputs

- Current mothership Python and TypeScript Task surfaces and known first-party compatibility evidence.

#### Outputs

- Reviewed current compatibility baseline for Python and TypeScript Task surfaces.

#### Changes

- Freeze current combined DevelopmentTask behavior as the continuing compatibility baseline.
- Preserve schemas, validators, renderers, fixtures, declarations, exports, the combined document wire shape, and canonical serialization for unchanged mappings.
- Prohibit independent TypeScript specialization semantics while maintaining current mirror behavior.
- Document that the Python inheritance additions require no schema, authoritative document, or consumer data migration.

#### Acceptance

- Unchanged authoritative mappings validate, serialize, and render identically.
- Current Python and TypeScript compatibility boundaries are explicit and tested.
- No current consumer must migrate merely because the Python class hierarchy includes Task, ArchitectureTask, and ImplementationTask.
- Any future compatibility change requires a separately authorized reviewed contract.

#### Non-goals

- Build a consumer registry.
- Change the current Task schema or authoritative documents.
- Add independent TypeScript Task specializations.
- Create a second provider.

### `establish-task-family-fixture-parity` — Establish Task-family fixtures and conformance

Prove generic and specialized record semantics, graphs, rendering, validation, and compatibility with language-neutral fixtures and mapped tests.

- Value: `task-family-conformance`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports.
- Reviewed current compatibility baseline for Python and TypeScript Task surfaces.

#### Outputs

- Reviewed Task-family fixture, conformance, rendering, and graph evidence.

#### Changes

- Audit existing fixtures and tests before adding any new conformance evidence.
- Verify canonical mappings, schema outcomes, graph invariants, deterministic rendering, and current wire compatibility.
- Cover duplicate identities, unresolved references, cycles, stale source evidence, and unsupported specialization shapes.
- Keep fixtures canonical and shared where Python and TypeScript behavior overlaps.

#### Acceptance

- Fixtures prove behavior rather than only type shape.
- Negative cases cover every currently enforced invariant.
- Rendering and mapping outputs are deterministic.
- Conformance gaps block Bootstrap integration and any future compatibility change.

#### Non-goals

- Treat passing fixtures as release authorization.
- Add independent TypeScript specializations.
- Reconstruct JSON from Markdown.

### `version-task-family-contract` — Confirm the Task-family contract and compatibility boundary

Declare the reviewed canonical mothership Python API, existing schema identity, and Python/TypeScript compatibility boundary without changing the combined DevelopmentTask wire shape or requiring migration.

- Value: `task-family-versioned-contract`
- Estimated size: `medium`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries)

#### Inputs

- Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports.
- Reviewed current compatibility baseline for Python and TypeScript Task surfaces.
- Reviewed Task-family fixture, conformance, rendering, and graph evidence.

#### Outputs

- Reviewed Task-family API, schema, compatibility, and exact-revision consumer contract.

#### Changes

- Declare the supported canonical Python imports and existing schema identity.
- Retain the TypeScript DevelopmentTask compatibility mirror without adding independent specialization semantics.
- Document exact-Git consumer pinning against the current schema, combined document wire shape, and canonical serialization contract.
- Require a separate reviewed authorization for any future schema, document, or compatibility change.

#### Acceptance

- One canonical mothership Python API and existing schema identity are explicit.
- Python and TypeScript compatibility boundaries are documented.
- Authoritative Task documents retain the existing schema and combined DevelopmentTask wire shape, and unchanged mappings retain canonical bytes.
- Bootstrap can pin the reviewed mothership revision without a Task-family data migration after its authoritative integration plan is separately corrected.
- No duplicate provider or copied authority is introduced.

#### Non-goals

- Migrate the Task schema or authoritative Task documents.
- Guarantee undiscovered consumer compatibility after a future breaking change.
- Publish another distribution.
- Move application adapters into the Task domain.

### `integrate-bootstrap-task-family` — Integrate Bootstrap with the mothership Task family

After a separately authorized no-migration correction to the Bootstrap integration plan, pin and consume the reviewed current mothership Task API and compatibility contract through application adapters only.

- Value: `bootstrap-task-family-integration`
- Estimated size: `large`
- Requirements bindings: `task-architecture` (Direct mothership Task-family ownership and completion architecture), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports.
- Reviewed Task-family fixture, conformance, rendering, and graph evidence.
- Reviewed Task-family API, schema, compatibility, and exact-revision consumer contract.
- Bootstrap coordination source requiring correction before execution: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision 34d5f54f61f9b09e973e93a6304c3bb52f8bb2fb, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id integrate-mothership-task-family.

#### Outputs

- Reviewed Bootstrap application integration against an exact mothership Task-family revision.

#### Changes

- Require a separately reviewed Bootstrap plan revision that removes the migration prerequisite and preserves Bootstrap as an application-only consumer.
- Pin an exact reviewed mothership revision in Bootstrap after that plan correction.
- Adapt FastAPI task-management, Pi harness, and control-console behavior to canonical mothership Task contracts.
- Preserve the current schema and combined DevelopmentTask wire contract; Bootstrap performs no Task-family data migration.
- Remove copied Task semantics, schemas, validators, renderers, fixtures, or provider code if any remain.
- Run Bootstrap application, package, and exact-Git integration checks.

#### Acceptance

- Bootstrap authoritative planning no longer requires Task-family schema, document, or migration behavior.
- Bootstrap imports canonical `projectkoios.tasks` semantics from the exact mothership revision.
- Bootstrap owns application adapters, not Task-domain semantics.
- No copied Task schema or implementation becomes independent authority.
- No Task-family schema or authoritative document migration is required for integration.
- Applicable integration checks pass at exact revisions.

#### Non-goals

- Implement Task semantics in Bootstrap.
- Create a standalone Task distribution.
- Move FastAPI or Pi behavior into the mothership Task domain.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `coordinate-mothership-task-family-completion` | `define-generic-task-contract` | Defines the minimal generic Task contract. |
| `coordinate-mothership-task-family-completion` | `implement-complete-mothership-task-family` | Implements all canonical Task classes directly in the mothership. |
| `coordinate-mothership-task-family-completion` | `preserve-current-task-family-compatibility` | Preserves current surfaces through explicit versioning. |
| `coordinate-mothership-task-family-completion` | `establish-task-family-fixture-parity` | Provides fixtures and conformance evidence. |
| `coordinate-mothership-task-family-completion` | `version-task-family-contract` | Confirms the canonical API and unchanged compatibility boundary. |
| `coordinate-mothership-task-family-completion` | `integrate-bootstrap-task-family` | Integrates Bootstrap as an exact consumer without copied semantics. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `define-generic-task-contract` | Reviewed YAGNI-bounded generic Task contract and deterministic mapping from current DevelopmentTask evidence. | `implement-complete-mothership-task-family` | Reviewed YAGNI-bounded generic Task contract and deterministic mapping from current DevelopmentTask evidence. | The complete family implements the reviewed generic contract. |
| `implement-complete-mothership-task-family` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | `establish-task-family-fixture-parity` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | Conformance evaluates the direct mothership implementation. |
| `preserve-current-task-family-compatibility` | Reviewed current compatibility baseline for Python and TypeScript Task surfaces. | `establish-task-family-fixture-parity` | Reviewed current compatibility baseline for Python and TypeScript Task surfaces. | Fixtures preserve the current compatibility obligations. |
| `implement-complete-mothership-task-family` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | `version-task-family-contract` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | The contract declaration describes the implemented canonical API. |
| `preserve-current-task-family-compatibility` | Reviewed current compatibility baseline for Python and TypeScript Task surfaces. | `version-task-family-contract` | Reviewed current compatibility baseline for Python and TypeScript Task surfaces. | The contract declaration preserves the current compatibility baseline. |
| `establish-task-family-fixture-parity` | Reviewed Task-family fixture, conformance, rendering, and graph evidence. | `version-task-family-contract` | Reviewed Task-family fixture, conformance, rendering, and graph evidence. | The contract declaration is bounded by reviewed conformance evidence. |
| `implement-complete-mothership-task-family` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | `integrate-bootstrap-task-family` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | Bootstrap consumes the complete canonical implementation. |
| `establish-task-family-fixture-parity` | Reviewed Task-family fixture, conformance, rendering, and graph evidence. | `integrate-bootstrap-task-family` | Reviewed Task-family fixture, conformance, rendering, and graph evidence. | Integration relies on reviewed conformance behavior. |
| `version-task-family-contract` | Reviewed Task-family API, schema, compatibility, and exact-revision consumer contract. | `integrate-bootstrap-task-family` | Reviewed Task-family API, schema, compatibility, and exact-revision consumer contract. | Bootstrap pins the reviewed current API, schema, and compatibility contract. |
