<!-- Generated from specs/json/tasks/development/task-specialization/index.json. -->

# Complete the Task family in the mothership

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/development/task-specialization/index.json`](../../../../specs/json/tasks/development/task-specialization/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/development/task-specialization/index.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.development-task-specialization`
- Document version: `0.5.0`
- Status: **Draft**
- Source SHA-256: `18b51f381073fe701d16b3f4cd98174a15f20537c97dcb5f7642a6ff2b594af7`

## Purpose

Complete the canonical projectkoios.tasks vertical slice directly and permanently in the mothership under the exact Bootstrap consumer-integration plan at https://github.com/eragasa/projectkoios-bootstrap.git revision 34d5f54f61f9b09e973e93a6304c3bb52f8bb2fb, authoritative path specs/json/tasks/pi-agent-console-mvp.json, document projectkoios.tasks.pi-agent-console-mvp, task integrate-mothership-task-family, without creating a second distribution, copied semantics, or an exhaustive consumer-inventory gate.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.development-task-specialization#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `task-document-schema` | specs/json/tasks/schema/v0/schema.json | `395241e4dcf85f8d8fe1329d38046dddc8c1710991832f1a2f39652e1bf3c2a8` | 6891 |
| `task-architecture` | specs/json/architecture/projectkoios/tasks/index.json | `8587c30bdaa09dd4f6214f7a3e3b26973f2c3c94ce54a6257bcf5d010940c0ae` | 7042 |
| `task-semantics` | src/python/projectkoios/tasks/docs/index.py | `69a64055a5973613139a09945e1621f49ac4cf79b70aaa0a37b85d66bf2b4f00` | 46313 |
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
- Bootstrap integration: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision 34d5f54f61f9b09e973e93a6304c3bb52f8bb2fb, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id integrate-mothership-task-family.

#### Outputs

- Reviewed direct mothership Task-family completion and integration plan.

#### Changes

- Define a YAGNI-bounded generic Task contract from current DevelopmentTask evidence.
- Implement Task, DevelopmentTask, ArchitectureTask, and ImplementationTask directly under the existing `projectkoios.tasks` source and test layout.
- Keep provenance out of generic Task until a demonstrated use case requires it; retain it only where document or specialized compatibility requires it.
- Establish fixtures, conformance, graph invariants, deterministic rendering, and schema/document migration.
- Version current Python and TypeScript compatibility changes and document migrations for known and unknown consumers.
- Integrate Bootstrap through application adapters that pin and consume an exact mothership revision without copying task semantics.

#### Acceptance

- The mothership is the sole implementation and distribution owner for `projectkoios.tasks`.
- No standalone Task distribution, permanent Task subproject, or Bootstrap Task implementation exists.
- Generic Task remains independent of provenance, development phases, FastAPI, Pi, Git, browser, apartment, and application-runtime concerns.
- All four Task classes, schemas, validation, rendering, fixtures, conformance, and migration live in canonical mothership locations.
- Unknown external consumers do not block implementation and follow versioned migration documentation.
- Bootstrap imports the exact mothership API through application adapters and owns no copied semantics.

#### Non-goals

- Create a second package or provider.
- Build an exhaustive consumer inventory or owner-attestation registry.
- Move general serialization or generic document foundations out of the mothership.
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
- Current DevelopmentTask authoritative JSON continues to reconstruct and render before explicit migration.
- No class imports Bootstrap or application-runtime code.
- Inheritance reflects is-a semantics and does not duplicate generic validation.

#### Non-goals

- Create another distribution.
- Copy Task classes into Bootstrap.
- Add runtime task execution or persistence.
- Invent specialization fields without reviewed evidence.

### `preserve-current-task-family-compatibility` — Preserve and version current Task compatibility

Keep current Python and TypeScript surfaces supported while direct mothership implementation and explicit schema versions are introduced.

- Value: `task-family-compatibility`
- Estimated size: `medium`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries)

#### Inputs

- Current mothership Python and TypeScript Task surfaces and known first-party compatibility evidence.

#### Outputs

- Reviewed versioned compatibility plan for current Python and TypeScript Task surfaces.

#### Changes

- Freeze current combined DevelopmentTask behavior as the migration baseline.
- Preserve schemas, validators, renderers, fixtures, declarations, exports, and canonical wire bytes until an explicit versioned migration.
- Prohibit independent TypeScript specialization semantics while maintaining current mirror behavior.
- Publish migration documentation for unknown external consumers without requiring exhaustive discovery.

#### Acceptance

- Current authoritative JSON validates and renders identically before explicit migration.
- Compatibility changes are versioned and documented.
- Known first-party consumers encountered during implementation receive migration treatment.
- Unknown external consumers are an accepted versioned breaking-change risk.

#### Non-goals

- Build a consumer registry.
- Preserve every historical behavior indefinitely.
- Change canonical bytes without a migration contract.
- Create a second provider.

### `establish-task-family-fixture-parity` — Establish Task-family fixtures and conformance

Prove generic and specialized record semantics, graphs, rendering, validation, and compatibility with language-neutral fixtures and mapped tests.

- Value: `task-family-conformance`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports.
- Reviewed versioned compatibility plan for current Python and TypeScript Task surfaces.

#### Outputs

- Reviewed Task-family fixture, conformance, rendering, and graph evidence.

#### Changes

- Add fixtures for generic and specialized records, mappings, graph relations, and validation failures.
- Verify canonical mappings, schema outcomes, graph invariants, deterministic rendering, and current wire compatibility.
- Cover duplicate identities, unresolved references, cycles, malformed migrations, stale source evidence, and unsupported specialization shapes.
- Keep fixtures canonical and shared where Python and TypeScript behavior overlaps.

#### Acceptance

- Fixtures prove behavior rather than only type shape.
- Negative cases cover every enforced invariant.
- Rendering and mapping outputs are deterministic.
- Conformance gaps block schema or document migration.

#### Non-goals

- Treat passing fixtures as release authorization.
- Add independent TypeScript specializations.
- Reconstruct JSON from Markdown.

### `define-deterministic-task-family-migration` — Define deterministic Task-family schema and document migration

Define versioned deterministic migration from current combined DevelopmentTask documents to the complete direct mothership Task family.

- Value: `task-family-deterministic-migration`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-architecture` (Direct mothership Task-family ownership and completion architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Reviewed YAGNI-bounded generic Task contract and deterministic mapping from current DevelopmentTask evidence.
- Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports.
- Reviewed versioned compatibility plan for current Python and TypeScript Task surfaces.
- Reviewed Task-family fixture, conformance, rendering, and graph evidence.

#### Outputs

- Reviewed deterministic Task-family schema and document migration contract.

#### Changes

- Define field ownership and conversion between generic and specialized records.
- Preserve authoritative JSON identity, source order, exact evidence, graph meaning, and generated-output derivation.
- Define schema versions, idempotence, failure behavior, and rollback boundaries.
- Keep generated Markdown derived and never reconstruct authoritative JSON from it.

#### Acceptance

- Equivalent inputs produce deterministic outputs.
- Repeated migration behavior is explicit.
- Current compatibility fields are preserved or intentionally versioned.
- No parallel canonical model remains after migration.

#### Non-goals

- Execute every document migration in the contract task.
- Discard source evidence.
- Create migration state outside reviewed artifacts.

### `migrate-current-task-documents` — Migrate current authoritative Task documents

Apply the reviewed schema and source migration to current mothership Task JSON and regenerate all derived documentation deterministically.

- Value: `task-family-document-migration`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-architecture` (Direct mothership Task-family ownership and completion architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports.
- Reviewed Task-family fixture, conformance, rendering, and graph evidence.
- Reviewed deterministic Task-family schema and document migration contract.

#### Outputs

- Reviewed migrated authoritative Task documents and deterministic generated output.

#### Changes

- Migrate authoritative JSON in place under the reviewed schema version.
- Preserve source evidence, task identities, graph semantics, and source order.
- Regenerate Markdown from authoritative JSON and refresh exact dependent hashes and provenance.
- Run schema, semantic, rendering, and topology checks across the full document family.

#### Acceptance

- Every maintained Task JSON validates under the intended schema version.
- Generated Markdown is current and deterministic.
- No authoritative data is reconstructed from Markdown.
- Dependent source hashes and byte counts are exact.

#### Non-goals

- Create numbered prototype copies before a durability boundary.
- Change task meaning solely to simplify migration.
- Treat generated output as authority.

### `version-task-family-contract` — Version the Task-family contract and compatibility migration

Publish one reviewed mothership API and schema version with explicit Python, TypeScript, document, and consumer migration guidance.

- Value: `task-family-versioned-contract`
- Estimated size: `medium`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries)

#### Inputs

- Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports.
- Reviewed deterministic Task-family schema and document migration contract.
- Reviewed migrated authoritative Task documents and deterministic generated output.

#### Outputs

- Reviewed versioned Task-family API, schema, compatibility, and migration release contract.

#### Changes

- Declare the supported canonical Python imports and schema identity.
- Version TypeScript compatibility changes without adding independent specialization semantics.
- Document migration from current combined documents and known first-party pins.
- Describe breaking changes for unknown external consumers without blocking implementation.

#### Acceptance

- One canonical mothership API and schema version are explicit.
- Python and TypeScript compatibility boundaries are documented.
- Migration guidance covers authoritative documents and package pins.
- No duplicate provider or copied authority is introduced.

#### Non-goals

- Guarantee undiscovered consumer compatibility.
- Publish another distribution.
- Move application adapters into the Task domain.

### `integrate-bootstrap-task-family` — Integrate Bootstrap with the mothership Task family

Use the exact published Bootstrap integration task to pin and consume the reviewed mothership Task API through application adapters only.

- Value: `bootstrap-task-family-integration`
- Estimated size: `large`
- Requirements bindings: `task-architecture` (Direct mothership Task-family ownership and completion architecture), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports.
- Reviewed Task-family fixture, conformance, rendering, and graph evidence.
- Reviewed versioned Task-family API, schema, compatibility, and migration release contract.
- Bootstrap integration: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision 34d5f54f61f9b09e973e93a6304c3bb52f8bb2fb, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id integrate-mothership-task-family.

#### Outputs

- Reviewed Bootstrap application integration against an exact mothership Task-family revision.

#### Changes

- Pin an exact reviewed mothership revision in Bootstrap.
- Adapt FastAPI task-management, Pi harness, and control-console behavior to canonical mothership Task contracts.
- Remove copied Task semantics, schemas, validators, renderers, fixtures, or provider code if any remain.
- Run Bootstrap application, package, and exact-Git integration checks.

#### Acceptance

- Bootstrap imports canonical `projectkoios.tasks` semantics from the exact mothership revision.
- Bootstrap owns application adapters, not Task-domain semantics.
- No copied Task schema or implementation becomes independent authority.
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
| `coordinate-mothership-task-family-completion` | `define-deterministic-task-family-migration` | Defines deterministic schema and document migration. |
| `coordinate-mothership-task-family-completion` | `migrate-current-task-documents` | Applies migration to authoritative Task documents. |
| `coordinate-mothership-task-family-completion` | `version-task-family-contract` | Publishes the canonical versioned compatibility contract. |
| `coordinate-mothership-task-family-completion` | `integrate-bootstrap-task-family` | Integrates Bootstrap as an exact consumer without copied semantics. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `define-generic-task-contract` | Reviewed YAGNI-bounded generic Task contract and deterministic mapping from current DevelopmentTask evidence. | `implement-complete-mothership-task-family` | Reviewed YAGNI-bounded generic Task contract and deterministic mapping from current DevelopmentTask evidence. | The complete family implements the reviewed generic contract. |
| `implement-complete-mothership-task-family` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | `establish-task-family-fixture-parity` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | Conformance evaluates the direct mothership implementation. |
| `preserve-current-task-family-compatibility` | Reviewed versioned compatibility plan for current Python and TypeScript Task surfaces. | `establish-task-family-fixture-parity` | Reviewed versioned compatibility plan for current Python and TypeScript Task surfaces. | Fixtures preserve current versioned compatibility obligations. |
| `define-generic-task-contract` | Reviewed YAGNI-bounded generic Task contract and deterministic mapping from current DevelopmentTask evidence. | `define-deterministic-task-family-migration` | Reviewed YAGNI-bounded generic Task contract and deterministic mapping from current DevelopmentTask evidence. | Migration derives common fields from the reviewed generic contract. |
| `implement-complete-mothership-task-family` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | `define-deterministic-task-family-migration` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | Migration targets the implemented canonical classes. |
| `preserve-current-task-family-compatibility` | Reviewed versioned compatibility plan for current Python and TypeScript Task surfaces. | `define-deterministic-task-family-migration` | Reviewed versioned compatibility plan for current Python and TypeScript Task surfaces. | Migration must account for current compatibility surfaces. |
| `establish-task-family-fixture-parity` | Reviewed Task-family fixture, conformance, rendering, and graph evidence. | `define-deterministic-task-family-migration` | Reviewed Task-family fixture, conformance, rendering, and graph evidence. | Migration behavior is constrained by conformance evidence. |
| `implement-complete-mothership-task-family` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | `migrate-current-task-documents` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | Documents migrate only after the canonical implementation exists. |
| `establish-task-family-fixture-parity` | Reviewed Task-family fixture, conformance, rendering, and graph evidence. | `migrate-current-task-documents` | Reviewed Task-family fixture, conformance, rendering, and graph evidence. | Document migration is checked by shared conformance fixtures. |
| `define-deterministic-task-family-migration` | Reviewed deterministic Task-family schema and document migration contract. | `migrate-current-task-documents` | Reviewed deterministic Task-family schema and document migration contract. | Authoritative JSON follows the reviewed deterministic migration. |
| `implement-complete-mothership-task-family` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | `version-task-family-contract` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | The versioned contract describes the implemented canonical API. |
| `define-deterministic-task-family-migration` | Reviewed deterministic Task-family schema and document migration contract. | `version-task-family-contract` | Reviewed deterministic Task-family schema and document migration contract. | Version guidance includes the deterministic migration contract. |
| `migrate-current-task-documents` | Reviewed migrated authoritative Task documents and deterministic generated output. | `version-task-family-contract` | Reviewed migrated authoritative Task documents and deterministic generated output. | The release contract includes validated migrated documents. |
| `implement-complete-mothership-task-family` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | `integrate-bootstrap-task-family` | Reviewed complete mothership Task-family implementation candidate under canonical projectkoios.tasks imports. | Bootstrap consumes the complete canonical implementation. |
| `establish-task-family-fixture-parity` | Reviewed Task-family fixture, conformance, rendering, and graph evidence. | `integrate-bootstrap-task-family` | Reviewed Task-family fixture, conformance, rendering, and graph evidence. | Integration relies on reviewed conformance behavior. |
| `version-task-family-contract` | Reviewed versioned Task-family API, schema, compatibility, and migration release contract. | `integrate-bootstrap-task-family` | Reviewed versioned Task-family API, schema, compatibility, and migration release contract. | Bootstrap pins the reviewed API and schema version. |
