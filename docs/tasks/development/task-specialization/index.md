<!-- Generated from specs/json/tasks/development/task-specialization/index.json. -->

# Establish specialized, review-gated development tasks

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/development/task-specialization/index.json`](../../../../specs/json/tasks/development/task-specialization/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/development/task-specialization/index.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.development-task-specialization`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `eee70973ad99dfb7d3e00ef7813175e5351c6cde4bf3be94a96758a891c8457c`

## Purpose

Plan and review the generic Task foundation, DevelopmentTask specialization, ArchitectureTask and ImplementationTask specializations, hierarchical task documents, and exact-revision human-acceptance gates before publishing them as current architecture or implementation.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.development-task-specialization#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `task-document-schema` | specs/json/tasks/schema/v0/schema.json | `88307415e0b14149c3caa7c9c7ca7e2d92f9cf4a45cd800199c8cc2ae90cb533` | 6852 |
| `task-architecture` | specs/json/architecture/projectkoios/tasks/index.json | `a4bbc40a326ef943a95b5558da062506a7eab6f25ca4f4a2a5ba75791d8bf579` | 2282 |
| `task-semantics` | src/python/projectkoios/tasks/docs/index.py | `310edfa1bf8fc01ece78a9b1201f080a052764e0f8f27955546bab6ba3d26792` | 46143 |
| `task-validator` | src/python/projectkoios/tasks/docs/validator.py | `473d33e3df304eb1839a3f16c27dc4fea183afcbf7e14b1b9b84ff76ac4669e3` | 5117 |
| `python-code-policy` | specs/json/policy/python/code.json | `1bc5ea7ea1196240b7734d37d1e99261d349ecf073592b6dbcc23cffc1158780` | 99087 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `f88b31f7bc32a01f58621137b78b1127008cd469d3c9470d1ed8946af2e429ed` | 28059 |
| `continuity-and-authorization-policy` | specs/json/policy/tasks/continuity-and-handoff.json | `20dd5223b59ca2fdde8a86ae2c9a87bef023069a6d5b568d386fde5bb90fb8a8` | 17104 |
| `product-architecture` | specs/json/architecture/_system/product/index.json | `fef9f88f65d34e86d9c0d30597370e90563910c3af24d6213a846b47b8e11b2b` | 3808 |

## Tasks

### `establish-specialized-development-tasks` — Establish specialized, review-gated development tasks

Provide reviewed generic and specialized task semantics in which DevelopmentTask reuses Task, ArchitectureTask and ImplementationTask reuse DevelopmentTask, substantial task documents decompose hierarchically, and every development phase requires exact-revision review and human acceptance evidence.

- Value: `task-semantic-integrity`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-architecture` (Current Tasks architecture boundary), `task-semantics` (Current DevelopmentTask and graph semantics), `task-validator` (Current configured validation boundary), `python-code-policy` (DataObject, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, and explicit authorization boundaries), `product-architecture` (Product and repository ownership boundaries)

#### Inputs

- Current Tasks schema, semantics, validation, architecture, and generated-document behavior.
- Current Python object, test, authority, and product-architecture rules.

#### Outputs

- Final human-acceptance evidence for the exact specialized task-system commit and artifact set.

#### Changes

- Complete planning, architecture, implementation, verification, and overall-review phases.
- Require iterative review and reconciliation followed by human acceptance of an exact revision in every phase.
- Define and implement Task, DevelopmentTask, ArchitectureTask, and ImplementationTask with explicit ownership.
- Define hierarchical task-document collections, cross-document references, and review-gate requirements.
- Establish authoritative JSON contracts and canonical standalone Python packages before any TypeScript package is planned or implemented.
- Keep task declarations non-executable and separate from workflow runtime state and external-action authority.

#### Acceptance

- Planning, architecture, implementation, testing, and overall review each bind findings and human acceptance to exact revisions.
- Task remains domain-neutral while DevelopmentTask, ArchitectureTask, and ImplementationTask add only true is-a semantics.
- Authoritative JSON schemas remain language-independent while Python is the first canonical semantic implementation.
- The Python packages run and remain testable without Node, TypeScript, Pi, or another programming harness.
- A TypeScript package is deferred to a separate downstream task after final human acceptance of the Python implementation and must conform through authoritative schemas and shared fixtures.
- The Tasks family remains declarative and grants no scheduling, execution, review, merge, release, or publication authority.
- Architecture, implementation, tests, authoritative JSON, and generated Markdown remain one reviewed vertical slice.
- No unresolved must-fix finding remains when final human acceptance is recorded externally.

#### Non-goals

- Implement a workflow engine or runtime review loop in Tasks code.
- Require every Task specialization to use software-development phases.
- Implement the deferred TypeScript package or a Pi-specific semantic core in this task.
- Publish speculative class architecture before exact-revision human acceptance.
- Create ADRs, numbered prototype generations, compatibility facades, or mutable progress records.

### `complete-specialized-task-planning` — Complete specialized task-system planning

Produce, iteratively review, reconcile, and obtain exact-revision human acceptance for the bounded specialized task-system plan.

- Value: `task-planning-gate`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current Tasks document contract), `task-architecture` (Current Tasks architecture boundary), `task-semantics` (Current task semantic implementation), `task-validator` (Current task validation behavior), `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Current Tasks schema, semantics, validation, architecture, and generated-document behavior.
- Current Python object, test, authority, and product-architecture rules.

#### Outputs

- Evidence of human acceptance for the exact reviewed specialized-task plan revision.

#### Changes

- Prepare the candidate plan.
- Repeat technical review and reconciliation until no unresolved must-fix finding remains.
- Record the human decision against the exact reviewed plan revision.

#### Acceptance

- The accepted plan distinguishes generic and specialized ownership, unresolved decisions, implementation boundaries, and verification evidence.
- The accepted plan sequences authoritative JSON contracts and canonical Python packages before a separately tasked TypeScript package.
- Technical outcome, finding disposition, operator input, and human decision remain separate.
- Acceptance evidence identifies the exact plan revision.

#### Non-goals

- Publish candidate design as current architecture.
- Begin architecture or implementation before plan acceptance.
- Treat technical review as human authorization.

### `plan-specialized-task-model` — Plan the specialized task model

Produce a bounded candidate plan for generic Task semantics, development specializations, hierarchical documents, review gates, migration, and vertical-slice verification.

- Value: `task-planning`
- Estimated size: `medium`
- Requirements bindings: `task-document-schema` (Current task record and graph shape), `task-semantics` (Current semantic field ownership), `continuity-and-authorization-policy` (Planning review and human decision separation)

#### Inputs

- Current Tasks schema, semantics, validation, architecture, and generated-document behavior.
- Current Python object, test, authority, and product-architecture rules.

#### Outputs

- Specialized task-system planning candidate.

#### Changes

- Inventory current generic and development-specific fields and invariants.
- Identify candidate package, class, schema, document-identity, collection, review, and migration boundaries.
- Record unresolved decisions, alternatives, risks, required evidence, and explicit non-goals.

#### Acceptance

- The candidate distinguishes generic Task semantics from development, architecture, and implementation specializations.
- The candidate identifies unresolved design decisions rather than silently choosing them.
- The candidate defines the evidence required before architecture begins.

#### Non-goals

- Publish candidate design as current architecture.
- Begin implementation before planning acceptance.
- Treat reviewer agreement as operator authorization.

### `review-and-reconcile-specialized-task-plan` — Review and reconcile the specialized task-system plan

Review each exact planning candidate, disposition findings, reconcile required changes, and repeat review until the candidate is technically ready for a human decision.

- Value: `task-planning-review`
- Estimated size: `medium`
- Requirements bindings: `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Specialized task-system planning candidate.

#### Outputs

- Reviewed specialized-task plan revision with no unresolved must-fix findings.

#### Changes

- Review scope, ownership, alternatives, dependencies, risks, non-goals, and evidence requirements.
- Record finding disposition, technical outcome, and required operator input separately.
- Revise the candidate when required and repeat review against the new exact revision.

#### Acceptance

- Every must-fix finding is resolved or the review remains not ready for acceptance.
- No review outcome is reused after a material candidate revision.
- The output identifies the exact reviewed plan revision.

#### Non-goals

- Record the human acceptance decision.
- Authorize architecture or implementation work.
- Encode the iteration as a cyclic task graph.

### `record-specialized-task-plan-acceptance` — Record human acceptance of the specialized task-system plan

Record the human decision for the exact technically reviewed plan revision without deriving or inferring acceptance.

- Value: `task-planning-acceptance`
- Estimated size: `small`
- Requirements bindings: `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Reviewed specialized-task plan revision with no unresolved must-fix findings.

#### Outputs

- Evidence of human acceptance for the exact reviewed specialized-task plan revision.

#### Changes

- Present the exact reviewed revision and unresolved non-blocking findings to the human authority.
- Record acceptance, rejection, deferral, or required information separately from the technical outcome.
- Bind any acceptance evidence to the exact reviewed plan revision.

#### Acceptance

- Acceptance evidence identifies the human authority, exact revision, scope, and decision.
- A changed plan requires new review and new human acceptance.
- Acceptance does not imply commit, push, merge, release, or publication authorization.

#### Non-goals

- Automatically infer acceptance.
- Permit an agent or technical reviewer to impersonate the human authority.
- Record mutable execution progress.

### `complete-specialized-task-architecture` — Complete specialized task-system architecture

Produce, iteratively review, reconcile, and obtain exact-revision human acceptance for the specialized task-system architecture and development review policy.

- Value: `task-architecture-gate`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current Tasks document contract), `task-architecture` (Current Tasks architecture boundary), `task-semantics` (Current task semantic implementation), `task-validator` (Current task validation behavior), `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized-task plan revision.

#### Outputs

- Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision.

#### Changes

- Define the candidate class, package, schema, collection, reference, review, and policy boundaries.
- Repeat architecture and policy review and reconciliation until no unresolved must-fix finding remains.
- Record the human decision against the exact reviewed architecture and policy revision.

#### Acceptance

- The accepted architecture defines true is-a inheritance and has-a review composition.
- The accepted policy separates review, human acceptance, and external-action authorization.
- Acceptance evidence identifies the exact architecture and policy revision.

#### Non-goals

- Implement before architecture acceptance.
- Publish speculative architecture as current.
- Put workflow runtime state in Tasks code.

### `define-specialized-task-architecture` — Define the specialized task architecture

Define the accepted class, package, schema, document-collection, cross-document reference, and review-gate architecture before implementation.

- Value: `task-architecture`
- Estimated size: `large`
- Requirements bindings: `task-architecture` (Current Tasks ownership and class inventory), `python-code-policy` (Inheritance, composition, naming, and vertical-slice rules), `product-architecture` (Cross-repository and product ownership)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized-task plan revision.

#### Outputs

- Specialized task-system architecture candidate.

#### Changes

- Define Task as the domain-neutral semantic boundary.
- Define DevelopmentTask as a Task specialization under projectkoios.development.tasks.
- Define ArchitectureTask and ImplementationTask as DevelopmentTask specializations under their owning namespaces.
- Define generic review requirements separately from development-phase review and human-acceptance gates.
- Define hierarchical task-document collections and qualified cross-document references.
- Define authoritative language-independent JSON contracts, canonical standalone Python packages, and a deferred downstream TypeScript conformance boundary.

#### Acceptance

- Every inheritance edge is a candidate true is-a relationship and review requirements use composition for has-a semantics.
- Generic Tasks code does not hardcode planning, architecture, implementation, or testing phases.
- Tasks code declares review and acceptance requirements but does not execute iteration or grant authority.
- Python owns the first canonical semantic implementation and exposes interfaces usable without Node, TypeScript, Pi, or another harness.
- The future TypeScript package is a separately reviewed consumer of authoritative schemas and shared conformance fixtures and cannot add independent authority semantics.
- The candidate identifies exact source, test, authoritative JSON, and generated-document paths.

#### Non-goals

- Create implementation files before architecture acceptance.
- Implement the deferred TypeScript package in the Python vertical slice.
- Place workflow runtime state in Tasks code.
- Use filesystem nesting as implicit dependency or authority.

### `define-development-review-policy` — Define review and human-acceptance policy for development tasks

Define authoritative policy requiring planning, architecture, implementation, testing, and overall-review candidates to repeat review and reconciliation until exact-revision human acceptance exists.

- Value: `review-governance`
- Estimated size: `large`
- Requirements bindings: `continuity-and-authorization-policy` (Existing review, decision, and authorization distinctions), `python-code-policy` (Policy and current-state architecture boundaries)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized-task plan revision.
- Specialized task-system architecture candidate.

#### Outputs

- JSON-first development review-and-acceptance policy candidate.

#### Changes

- Define candidate, review, finding disposition, technical outcome, reconciliation, operator input, and human acceptance semantics.
- Require acceptance evidence to bind an exact commit, artifact hash, or document revision.
- Separate review success and human acceptance from implementation, merge, release, publication, and migration authorization.
- Prepare authoritative Policy JSON and generated Markdown as one candidate revision.

#### Acceptance

- Finding disposition, technical outcome, operator input, and human decision remain separate concepts.
- A new candidate revision invalidates review and acceptance evidence for an earlier revision.
- Iteration is a required protocol but is not encoded as a cyclic Tasks graph or mutable progress log.
- The policy candidate does not grant execution or external-action authority.

#### Non-goals

- Implement workflow execution or reviewer assignment.
- Represent human acceptance as an automatically computed Boolean.
- Permit technical review to authorize merge, release, or publication.

### `review-and-reconcile-specialized-task-architecture` — Review and reconcile specialized task-system architecture

Jointly review the architecture and policy candidates, reconcile findings, and repeat review until the exact combined revision is technically ready for a human decision.

- Value: `task-architecture-review`
- Estimated size: `large`
- Requirements bindings: `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries), `python-code-policy` (Python object ownership and vertical-slice rules), `python-testing-policy` (Mapped verification and review evidence rules)

#### Inputs

- Specialized task-system architecture candidate.
- JSON-first development review-and-acceptance policy candidate.

#### Outputs

- Reviewed specialized-task architecture and policy revision with no unresolved must-fix findings.

#### Changes

- Review inheritance, composition, package ownership, schema specialization, collection semantics, review gates, authority, migration, and verification design.
- Review Policy JSON and generated Markdown for consistency with the candidate architecture.
- Reconcile findings and repeat joint review against every materially revised candidate set.

#### Acceptance

- No must-fix architecture or policy finding remains unresolved.
- The reviewed architecture and policy identify one exact correlated revision.
- Technical outcome and required operator input remain separate from human acceptance.

#### Non-goals

- Implement the candidate architecture.
- Record human acceptance.
- Permit policy to grant operational authority.

### `record-specialized-task-architecture-acceptance` — Record human acceptance of specialized task-system architecture

Record the human decision for the exact jointly reviewed architecture and policy revision.

- Value: `task-architecture-acceptance`
- Estimated size: `small`
- Requirements bindings: `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Reviewed specialized-task architecture and policy revision with no unresolved must-fix findings.

#### Outputs

- Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision.

#### Changes

- Present the exact reviewed architecture, policy, residual findings, and implementation consequences.
- Record the human decision and its exact scope.
- Bind acceptance evidence to the correlated architecture and policy revision.

#### Acceptance

- Acceptance evidence identifies the exact architecture and policy revision.
- Any material architecture or policy change requires renewed review and acceptance.
- Acceptance authorizes neither Git actions nor implementation unless separately stated.

#### Non-goals

- Infer acceptance from technical review.
- Allow partial evidence to represent the correlated revision.
- Publish or implement automatically.

### `complete-specialized-task-implementation` — Complete specialized task-system implementation

Implement the accepted generic and specialized task boundaries, migrate the canonical Tasks family, and obtain exact-revision human acceptance after iterative implementation review.

- Value: `task-implementation-gate`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current Tasks document contract), `task-architecture` (Current Tasks architecture boundary), `task-semantics` (Current task semantic implementation), `task-validator` (Current task validation behavior), `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision.

#### Outputs

- Evidence of human acceptance for the exact reviewed specialized task-system implementation revision.

#### Changes

- Implement generic Task, DevelopmentTask, ArchitectureTask, and ImplementationTask vertical slices.
- Migrate the current Tasks family canonically.
- Repeat implementation review and reconciliation until no unresolved must-fix finding remains.
- Record the human decision against the exact reviewed implementation revision.

#### Acceptance

- Source, tests, authoritative Architecture and Policy JSON, schemas, and generated documents form one correlated revision.
- No obsolete parallel implementation or unsupported compatibility alias remains.
- Acceptance evidence identifies the exact implementation revision.

#### Non-goals

- Execute runtime workflows.
- Change unrelated owner repositories.
- Treat implementation review as merge or release authorization.

### `implement-generic-task-foundation` — Implement the generic Task foundation

Extract domain-neutral Task, reference, graph, collection, and generic review-requirement semantics from the current development-specific implementation.

- Value: `generic-task-reuse`
- Estimated size: `large`
- Requirements bindings: `task-semantics` (Current combined task semantics to separate), `task-validator` (Current local graph validation to generalize), `python-testing-policy` (Required mapped test organization)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision.

#### Outputs

- Generic Task implementation candidate and mapped tests.

#### Changes

- Implement generic immutable Task semantics and qualified references.
- Implement recursive task-document collections and explicit cross-document decomposition and dependency edges.
- Implement generic review requirements without development-phase assumptions.
- Update authoritative Architecture JSON and mapped tests in the same candidate vertical slice.

#### Acceptance

- Generic classes contain no planning, architecture, implementation, testing, or GitHub-specific assumptions.
- Collection validation resolves qualified references and rejects duplicate identities and local or cross-document cycles.
- Rendering remains deterministic and never derives execution state or authority.
- The canonical Python package and standalone interface run and remain testable without Node, TypeScript, Pi, or another harness.
- All touched tests follow class ownership, repository-root fixture, typing, and documentation policy.

#### Non-goals

- Implement DevelopmentTask specializations in the generic package.
- Implement the separately planned TypeScript package or a harness-specific semantic implementation.
- Execute review loops or external actions.
- Retain obsolete parallel implementations or compatibility aliases without a durability requirement.

### `implement-development-task-specialization` — Implement DevelopmentTask as a Task specialization

Move development-only changes, non-goals, value, sizing, phase-gate, and review-acceptance requirements into projectkoios.development.tasks while reusing generic Task semantics.

- Value: `development-task-reuse`
- Estimated size: `large`
- Requirements bindings: `task-semantics` (Current DevelopmentTask fields and mapping behavior), `python-code-policy` (Nominal inheritance and DataObject rules), `python-testing-policy` (Specialization test requirements)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision.
- Generic Task implementation candidate and mapped tests.

#### Outputs

- DevelopmentTask implementation candidate and mapped tests.

#### Changes

- Implement DevelopmentTask as a true Task subtype.
- Implement development task documents and review-gate declarations without runtime workflow state.
- Update authoritative Architecture JSON and mapped tests in the same candidate vertical slice.

#### Acceptance

- DevelopmentTask reuses generic identities, inputs, outputs, evidence, and graph semantics.
- Development-only fields are absent from generic Task.
- Review gates require external human acceptance evidence but do not claim to produce or authorize it.

#### Non-goals

- Put ArchitectureTask or ImplementationTask owner-specific invariants directly on DevelopmentTask.
- Implement runtime iteration or mutable task status.
- Change unrelated task documents during specialization.

### `implement-architecture-task-specialization` — Implement ArchitectureTask as a DevelopmentTask specialization

Provide projectkoios.architecture.tasks semantics for architecture-owned sources, affected components, vertical slices, generated outputs, topology evidence, and architecture review requirements.

- Value: `architecture-task-integrity`
- Estimated size: `medium`
- Requirements bindings: `task-architecture` (Current Tasks architecture integration), `product-architecture` (Product and capability repository ownership), `python-code-policy` (Vertical-slice and source-authority rules)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision.
- DevelopmentTask implementation candidate and mapped tests.

#### Outputs

- ArchitectureTask implementation candidate and mapped tests.

#### Changes

- Implement ArchitectureTask as a true DevelopmentTask subtype.
- Represent architecture source ownership and required vertical-slice evidence without embedding renderer or validator services.
- Update authoritative Architecture JSON and mapped tests in the same candidate vertical slice.

#### Acceptance

- ArchitectureTask adds only architecture-specific invariants and reuses DevelopmentTask behavior.
- Architecture tasks identify authoritative JSON sources and generated outputs without treating Markdown as authority.
- Architecture review evidence is distinct from human acceptance and external-action authorization.

#### Non-goals

- Make every DevelopmentTask an ArchitectureTask.
- Publish speculative architecture before implementation and mapped tests exist.
- Put capability-repository implementation ownership in the mothership repository.

### `implement-implementation-task-specialization` — Implement ImplementationTask as a DevelopmentTask specialization

Provide projectkoios.implementation.tasks semantics for intended source changes, owner repositories, mapped implementation evidence, and implementation review requirements.

- Value: `implementation-task-integrity`
- Estimated size: `medium`
- Requirements bindings: `product-architecture` (Owner repository routing boundary), `python-code-policy` (Implementation ownership and helper rules), `continuity-and-authorization-policy` (Implementation and authorization separation)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision.
- DevelopmentTask implementation candidate and mapped tests.

#### Outputs

- ImplementationTask implementation candidate and mapped tests.

#### Changes

- Implement ImplementationTask as a true DevelopmentTask subtype.
- Represent implementation ownership, source boundaries, intended changes, and mapped evidence without granting execution authority.
- Update authoritative Architecture JSON and mapped tests in the same candidate vertical slice.

#### Acceptance

- ImplementationTask adds only implementation-specific invariants and reuses DevelopmentTask behavior.
- Owner repository and source boundaries remain explicit and repository-relative.
- Implementation review evidence is distinct from testing, human acceptance, and merge or release authorization.

#### Non-goals

- Execute commands, schedule work, or mutate repositories.
- Duplicate ArchitectureTask or testing semantics.
- Create a generic Utils or Helpers boundary for implementation behavior.

### `migrate-existing-task-family` — Migrate the existing Tasks family canonically

Move current combined task semantics, Architecture, tests, and task documents to the accepted generic and specialized boundaries without parallel implementations or unsupported compatibility aliases.

- Value: `canonical-task-migration`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current schema and document identity boundary), `task-semantics` (Current implementation migration source), `task-architecture` (Current Architecture migration source)

#### Inputs

- Generic Task implementation candidate and mapped tests.
- DevelopmentTask implementation candidate and mapped tests.
- ArchitectureTask implementation candidate and mapped tests.
- ImplementationTask implementation candidate and mapped tests.

#### Outputs

- Canonical Tasks-family migration candidate.

#### Changes

- Update the Tasks schema and identifiers for generic and specialized documents.
- Move classes, Architecture JSON, tests, and generated documentation to their accepted owners.
- Migrate current authoritative Tasks documents without reconstructing JSON from Markdown.
- Remove superseded prototype paths in the same candidate slice.

#### Acceptance

- One canonical implementation and document identity remains for each accepted semantic boundary.
- Every authoritative source renders deterministically to its configured output.
- No current document or test imports superseded paths.
- Git history carries prototype history without tombstones or numbered migration documents.

#### Non-goals

- Maintain compatibility solely for unreleased prototype paths.
- Change unrelated Architecture, Policy, or Tasks documents.
- Treat migration completion as release or publication authorization.

### `review-and-reconcile-specialized-task-implementation` — Review and reconcile the specialized task-system implementation

Review the complete migrated implementation candidate, reconcile findings across every correlated source and generated artifact, and repeat review until technically ready for a human decision.

- Value: `task-implementation-review`
- Estimated size: `large`
- Requirements bindings: `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries), `python-code-policy` (Python object ownership and vertical-slice rules), `python-testing-policy` (Mapped verification and review evidence rules)

#### Inputs

- Canonical Tasks-family migration candidate.

#### Outputs

- Reviewed specialized task-system implementation revision with no unresolved must-fix findings.

#### Changes

- Review generic and specialized ownership, inheritance, composition, schemas, migrations, tests, rendering, and authority boundaries.
- Reconcile findings across source, tests, authoritative JSON, and generated documents.
- Repeat review after every material implementation or generated-artifact revision.

#### Acceptance

- No must-fix implementation finding remains unresolved.
- The reviewed output identifies one exact correlated implementation revision.
- Technical outcome and operator input remain separate from human acceptance and Git authorization.

#### Non-goals

- Run the later complete verification phase.
- Record human acceptance.
- Commit, push, merge, or release.

### `record-specialized-task-implementation-acceptance` — Record human acceptance of the specialized task-system implementation

Record the human decision for the exact reviewed implementation revision before complete verification begins.

- Value: `task-implementation-acceptance`
- Estimated size: `small`
- Requirements bindings: `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Reviewed specialized task-system implementation revision with no unresolved must-fix findings.

#### Outputs

- Evidence of human acceptance for the exact reviewed specialized task-system implementation revision.

#### Changes

- Present the exact reviewed implementation revision and residual findings.
- Record the human decision and exact accepted scope.
- Invalidate acceptance after any material implementation change.

#### Acceptance

- Acceptance evidence identifies the exact correlated implementation revision.
- The decision remains separate from verification outcome and Git authorization.
- A changed implementation requires renewed review and acceptance.

#### Non-goals

- Infer acceptance from passing focused tests.
- Authorize commit or release.
- Skip complete verification.

### `complete-specialized-task-verification` — Complete specialized task-system verification

Produce complete verification evidence, iteratively review and reconcile it, and obtain exact-revision human acceptance.

- Value: `task-verification-gate`
- Estimated size: `large`
- Requirements bindings: `python-code-policy` (Python object ownership and vertical-slice rules), `python-testing-policy` (Mapped verification and review evidence rules), `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized task-system implementation revision.

#### Outputs

- Evidence of human acceptance for the exact reviewed specialized task-system verification revision.

#### Changes

- Run focused and complete validation against the exact accepted implementation revision.
- Repeat verification review and reconciliation until no unresolved must-fix finding remains.
- Record the human decision against the exact reviewed verification revision.

#### Acceptance

- Verification covers positive and negative schema, graph, collection, rendering, migration, and authority cases.
- The exact implementation and verification revisions remain correlated.
- Acceptance evidence identifies the exact reviewed verification revision.

#### Non-goals

- Treat test success as automatic human acceptance.
- Perform external actions.
- Expand into unrelated owner repositories.

### `verify-specialized-task-system` — Verify the specialized task system

Provide mapped schema, semantic, collection, rendering, migration, and specialization evidence for the complete accepted task-system slice.

- Value: `task-system-assurance`
- Estimated size: `large`
- Requirements bindings: `python-testing-policy` (Test ownership, documentation, and validation requirements), `task-validator` (Current validator behavior and negative cases), `continuity-and-authorization-policy` (Verification, review, and acceptance separation)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized task-system implementation revision.

#### Outputs

- Specialized task-system verification candidate.

#### Changes

- Verify generic and specialized schema reconstruction and canonical serialization.
- Verify local and cross-document graph resolution, hierarchy, cycle rejection, and deterministic rendering.
- Verify review-gate evidence requirements without executing or authorizing a workflow.
- Run complete repository checks against the exact implementation revision.

#### Acceptance

- Focused and complete tests pass for the exact implementation revision.
- Architecture, Policy, and Tasks rendering and topology checks pass.
- Negative cases cover unresolved references, duplicate identities, graph cycles, stale acceptance evidence, and authority confusion.
- Verification does not claim scientific, publication, migration, or release acceptance.

#### Non-goals

- Use passing tests as human acceptance automatically.
- Exercise real external actions or workflow execution.
- Expand testing into unrelated owner repositories without accepted boundaries.

### `review-and-reconcile-specialized-task-verification` — Review and reconcile specialized task-system verification

Review the complete verification candidate, reconcile implementation or evidence findings, rerun affected checks, and repeat review until technically ready for a human decision.

- Value: `task-verification-review`
- Estimated size: `medium`
- Requirements bindings: `python-code-policy` (Python object ownership and vertical-slice rules), `python-testing-policy` (Mapped verification and review evidence rules), `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Specialized task-system verification candidate.

#### Outputs

- Reviewed specialized task-system verification revision with no unresolved must-fix findings.

#### Changes

- Review command coverage, negative cases, exact-revision binding, deterministic outputs, and residual risks.
- Return material implementation findings to the affected implementation artifacts and invalidate stale evidence.
- Repeat affected checks and review against the new exact revision.

#### Acceptance

- No must-fix verification or implementation finding remains unresolved.
- All reported commands and evidence refer to the exact reviewed revision.
- The output separates technical outcome, finding disposition, operator input, and human decision.

#### Non-goals

- Record human acceptance.
- Hide failing or stale evidence.
- Authorize external actions.

### `record-specialized-task-verification-acceptance` — Record human acceptance of specialized task-system verification

Record the human decision for the exact reviewed verification and implementation revision.

- Value: `task-verification-acceptance`
- Estimated size: `small`
- Requirements bindings: `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Reviewed specialized task-system verification revision with no unresolved must-fix findings.

#### Outputs

- Evidence of human acceptance for the exact reviewed specialized task-system verification revision.

#### Changes

- Present the exact reviewed verification set, correlated implementation revision, residual risks, and non-blocking findings.
- Record the human decision and scope.
- Invalidate acceptance after a material implementation or verification change.

#### Acceptance

- Acceptance evidence identifies the exact implementation and verification revision.
- Acceptance remains separate from overall review and Git authorization.
- Any material change requires renewed verification review and acceptance.

#### Non-goals

- Infer acceptance from command exit codes.
- Skip overall review.
- Authorize release or publication.

### `complete-specialized-task-overall-review` — Complete the overall specialized task-system review

Review all accepted phase evidence as one correlated artifact set, reconcile cross-cutting findings, repeat overall review, and obtain final exact-revision human acceptance.

- Value: `task-overall-review-gate`
- Estimated size: `large`
- Requirements bindings: `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized-task plan revision.
- Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision.
- Evidence of human acceptance for the exact reviewed specialized task-system implementation revision.
- Evidence of human acceptance for the exact reviewed specialized task-system verification revision.

#### Outputs

- Final human-acceptance evidence for the exact specialized task-system commit and artifact set.

#### Changes

- Conduct cross-phase review.
- Reconcile findings and reopen invalidated phase evidence.
- Repeat overall review until the exact correlated set has no unresolved must-fix finding.
- Record the final human decision for the exact artifact set.

#### Acceptance

- Every phase acceptance remains valid for artifacts in the exact final set.
- No stale evidence survives a material revision.
- The final decision remains separate from Git, release, and publication authorization.

#### Non-goals

- Aggregate mutable progress.
- Bypass owner review.
- Authorize downstream work automatically.

### `conduct-overall-task-system-review` — Conduct the overall specialized task-system review

Review the accepted planning, architecture, policy, implementation, migration, and verification evidence as one coherent exact artifact set and reconcile cross-cutting findings before final human acceptance.

- Value: `task-system-acceptance`
- Estimated size: `medium`
- Requirements bindings: `continuity-and-authorization-policy` (Overall review, human decision, and authorization boundaries), `product-architecture` (Cross-component ownership consistency)

#### Inputs

- Evidence of human acceptance for the exact reviewed specialized-task plan revision.
- Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision.
- Evidence of human acceptance for the exact reviewed specialized task-system implementation revision.
- Evidence of human acceptance for the exact reviewed specialized task-system verification revision.

#### Outputs

- Overall specialized task-system review findings and technical outcome.

#### Changes

- Review cross-boundary class ownership, inheritance, composition, schema, rendering, migration, verification, and authority semantics.
- Confirm each phase acceptance refers to artifacts present in the exact overall candidate set.
- Record cross-cutting findings, technical outcome, and required operator input separately.

#### Acceptance

- Every finding identifies affected phase evidence and exact artifacts.
- The technical outcome does not impersonate the human decision.
- Material findings identify which phase acceptances are invalidated and must be renewed.

#### Non-goals

- Aggregate mutable progress or reviewer chronology into the Tasks document.
- Bypass owner review because individual tests pass.
- Authorize downstream version-management implementation automatically.

### `reconcile-and-rereview-overall-task-system` — Reconcile and re-review the overall specialized task system

Resolve cross-cutting findings, reopen and renew affected phase evidence, and repeat overall review until the exact correlated artifact set is technically ready for a final human decision.

- Value: `task-overall-reconciliation`
- Estimated size: `large`
- Requirements bindings: `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Overall specialized task-system review findings and technical outcome.

#### Outputs

- Final reviewed specialized task-system artifact set with no unresolved must-fix findings.

#### Changes

- Reconcile every must-fix overall finding in its owning phase.
- Repeat affected phase review and human-acceptance gates after material revisions.
- Repeat overall review against the exact renewed artifact and evidence set.

#### Acceptance

- No stale phase acceptance remains after material changes.
- No must-fix overall finding remains unresolved.
- The output identifies the exact final commit and correlated artifact set.

#### Non-goals

- Record the final human decision.
- Suppress findings to preserve earlier acceptance.
- Create cyclic graph edges for operational iteration.

### `record-final-task-system-acceptance` — Record final human acceptance of the specialized task system

Record the final human decision for the exact overall-reviewed commit and artifact set.

- Value: `task-system-final-acceptance`
- Estimated size: `small`
- Requirements bindings: `continuity-and-authorization-policy` (Review, operator-input, human-decision, and authorization boundaries)

#### Inputs

- Final reviewed specialized task-system artifact set with no unresolved must-fix findings.

#### Outputs

- Final human-acceptance evidence for the exact specialized task-system commit and artifact set.

#### Changes

- Present the exact final artifact set, phase evidence, residual risks, and non-blocking findings.
- Record acceptance, rejection, deferral, or required information against the exact set.
- Keep any external-action authorization separate and explicit.

#### Acceptance

- The decision identifies the human authority, exact commit, artifact set, scope, and disposition.
- A material change invalidates final acceptance and requires renewed affected gates and overall review.
- Acceptance alone does not authorize commit, push, merge, release, publication, or deployment.

#### Non-goals

- Infer acceptance automatically.
- Combine acceptance with external-action authorization.
- Claim completion after a material unreviewed change.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `establish-specialized-development-tasks` | `complete-specialized-task-planning` | Produces the exact human-accepted plan required before architecture. |
| `establish-specialized-development-tasks` | `complete-specialized-task-architecture` | Produces the exact human-accepted architecture and review policy required before implementation. |
| `establish-specialized-development-tasks` | `complete-specialized-task-implementation` | Produces the exact human-accepted generic and specialized implementation revision. |
| `establish-specialized-development-tasks` | `complete-specialized-task-verification` | Produces exact reviewed and human-accepted verification evidence. |
| `establish-specialized-development-tasks` | `complete-specialized-task-overall-review` | Produces final human acceptance for the complete correlated artifact set. |
| `complete-specialized-task-planning` | `plan-specialized-task-model` | Prepares the bounded planning candidate. |
| `complete-specialized-task-planning` | `review-and-reconcile-specialized-task-plan` | Iteratively reviews and reconciles the planning candidate. |
| `complete-specialized-task-planning` | `record-specialized-task-plan-acceptance` | Records the human decision for the exact reviewed plan. |
| `complete-specialized-task-architecture` | `define-specialized-task-architecture` | Prepares the class, package, schema, collection, and reference architecture candidate. |
| `complete-specialized-task-architecture` | `define-development-review-policy` | Prepares the correlated review-and-acceptance policy candidate. |
| `complete-specialized-task-architecture` | `review-and-reconcile-specialized-task-architecture` | Iteratively reviews and reconciles the architecture and policy candidates. |
| `complete-specialized-task-architecture` | `record-specialized-task-architecture-acceptance` | Records the human decision for the exact reviewed architecture and policy. |
| `complete-specialized-task-implementation` | `implement-generic-task-foundation` | Implements the reusable Task foundation and collection semantics. |
| `complete-specialized-task-implementation` | `implement-development-task-specialization` | Implements DevelopmentTask as a Task specialization. |
| `complete-specialized-task-implementation` | `implement-architecture-task-specialization` | Implements ArchitectureTask as a DevelopmentTask specialization. |
| `complete-specialized-task-implementation` | `implement-implementation-task-specialization` | Implements ImplementationTask as a DevelopmentTask specialization. |
| `complete-specialized-task-implementation` | `migrate-existing-task-family` | Migrates existing Tasks code and documents to the canonical accepted boundaries. |
| `complete-specialized-task-implementation` | `review-and-reconcile-specialized-task-implementation` | Iteratively reviews and reconciles the complete implementation candidate. |
| `complete-specialized-task-implementation` | `record-specialized-task-implementation-acceptance` | Records the human decision for the exact reviewed implementation. |
| `complete-specialized-task-verification` | `verify-specialized-task-system` | Produces complete mapped verification evidence. |
| `complete-specialized-task-verification` | `review-and-reconcile-specialized-task-verification` | Iteratively reviews and reconciles verification and affected implementation evidence. |
| `complete-specialized-task-verification` | `record-specialized-task-verification-acceptance` | Records the human decision for the exact reviewed verification set. |
| `complete-specialized-task-overall-review` | `conduct-overall-task-system-review` | Reviews all accepted phase evidence as one exact correlated set. |
| `complete-specialized-task-overall-review` | `reconcile-and-rereview-overall-task-system` | Reconciles cross-cutting findings and renews invalidated phase evidence. |
| `complete-specialized-task-overall-review` | `record-final-task-system-acceptance` | Records the final human decision for the exact complete artifact set. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `plan-specialized-task-model` | Specialized task-system planning candidate. | `review-and-reconcile-specialized-task-plan` | Specialized task-system planning candidate. | Planning review evaluates the exact candidate revision. |
| `review-and-reconcile-specialized-task-plan` | Reviewed specialized-task plan revision with no unresolved must-fix findings. | `record-specialized-task-plan-acceptance` | Reviewed specialized-task plan revision with no unresolved must-fix findings. | The human decision is requested only for a technically reviewed exact plan revision. |
| `record-specialized-task-plan-acceptance` | Evidence of human acceptance for the exact reviewed specialized-task plan revision. | `define-specialized-task-architecture` | Evidence of human acceptance for the exact reviewed specialized-task plan revision. | Architecture begins only after exact-revision human acceptance of the plan. |
| `record-specialized-task-plan-acceptance` | Evidence of human acceptance for the exact reviewed specialized-task plan revision. | `define-development-review-policy` | Evidence of human acceptance for the exact reviewed specialized-task plan revision. | Policy design remains within the exact accepted plan. |
| `define-specialized-task-architecture` | Specialized task-system architecture candidate. | `define-development-review-policy` | Specialized task-system architecture candidate. | Review policy uses the candidate architecture responsibility boundaries. |
| `define-specialized-task-architecture` | Specialized task-system architecture candidate. | `review-and-reconcile-specialized-task-architecture` | Specialized task-system architecture candidate. | Joint review evaluates the exact architecture candidate. |
| `define-development-review-policy` | JSON-first development review-and-acceptance policy candidate. | `review-and-reconcile-specialized-task-architecture` | JSON-first development review-and-acceptance policy candidate. | Joint review evaluates the correlated policy candidate. |
| `review-and-reconcile-specialized-task-architecture` | Reviewed specialized-task architecture and policy revision with no unresolved must-fix findings. | `record-specialized-task-architecture-acceptance` | Reviewed specialized-task architecture and policy revision with no unresolved must-fix findings. | The human decision is requested only for the jointly reviewed architecture and policy revision. |
| `record-specialized-task-architecture-acceptance` | Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision. | `implement-generic-task-foundation` | Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision. | Generic implementation begins only after exact-revision architecture and policy acceptance. |
| `record-specialized-task-architecture-acceptance` | Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision. | `implement-development-task-specialization` | Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision. | Development specialization remains bound to the accepted architecture and policy. |
| `implement-generic-task-foundation` | Generic Task implementation candidate and mapped tests. | `implement-development-task-specialization` | Generic Task implementation candidate and mapped tests. | DevelopmentTask reuses the generic Task candidate. |
| `record-specialized-task-architecture-acceptance` | Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision. | `implement-architecture-task-specialization` | Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision. | ArchitectureTask implementation remains bound to accepted architecture and policy. |
| `implement-development-task-specialization` | DevelopmentTask implementation candidate and mapped tests. | `implement-architecture-task-specialization` | DevelopmentTask implementation candidate and mapped tests. | ArchitectureTask reuses the DevelopmentTask candidate. |
| `record-specialized-task-architecture-acceptance` | Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision. | `implement-implementation-task-specialization` | Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision. | ImplementationTask implementation remains bound to accepted architecture and policy. |
| `implement-development-task-specialization` | DevelopmentTask implementation candidate and mapped tests. | `implement-implementation-task-specialization` | DevelopmentTask implementation candidate and mapped tests. | ImplementationTask reuses the DevelopmentTask candidate. |
| `implement-generic-task-foundation` | Generic Task implementation candidate and mapped tests. | `migrate-existing-task-family` | Generic Task implementation candidate and mapped tests. | Migration requires the generic destination candidate. |
| `implement-development-task-specialization` | DevelopmentTask implementation candidate and mapped tests. | `migrate-existing-task-family` | DevelopmentTask implementation candidate and mapped tests. | Migration requires the development destination candidate. |
| `implement-architecture-task-specialization` | ArchitectureTask implementation candidate and mapped tests. | `migrate-existing-task-family` | ArchitectureTask implementation candidate and mapped tests. | Migration requires the ArchitectureTask candidate. |
| `implement-implementation-task-specialization` | ImplementationTask implementation candidate and mapped tests. | `migrate-existing-task-family` | ImplementationTask implementation candidate and mapped tests. | Migration requires the ImplementationTask candidate. |
| `migrate-existing-task-family` | Canonical Tasks-family migration candidate. | `review-and-reconcile-specialized-task-implementation` | Canonical Tasks-family migration candidate. | Implementation review evaluates the complete canonical migrated candidate. |
| `review-and-reconcile-specialized-task-implementation` | Reviewed specialized task-system implementation revision with no unresolved must-fix findings. | `record-specialized-task-implementation-acceptance` | Reviewed specialized task-system implementation revision with no unresolved must-fix findings. | The human decision is requested only for the exact technically reviewed implementation. |
| `record-specialized-task-implementation-acceptance` | Evidence of human acceptance for the exact reviewed specialized task-system implementation revision. | `verify-specialized-task-system` | Evidence of human acceptance for the exact reviewed specialized task-system implementation revision. | Complete verification begins against the exact accepted implementation revision. |
| `verify-specialized-task-system` | Specialized task-system verification candidate. | `review-and-reconcile-specialized-task-verification` | Specialized task-system verification candidate. | Verification review evaluates the exact evidence candidate. |
| `review-and-reconcile-specialized-task-verification` | Reviewed specialized task-system verification revision with no unresolved must-fix findings. | `record-specialized-task-verification-acceptance` | Reviewed specialized task-system verification revision with no unresolved must-fix findings. | The human decision is requested only for the exact reviewed verification set. |
| `record-specialized-task-plan-acceptance` | Evidence of human acceptance for the exact reviewed specialized-task plan revision. | `conduct-overall-task-system-review` | Evidence of human acceptance for the exact reviewed specialized-task plan revision. | Overall review confirms final artifacts still satisfy the accepted plan. |
| `record-specialized-task-architecture-acceptance` | Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision. | `conduct-overall-task-system-review` | Evidence of human acceptance for the exact reviewed specialized-task architecture and policy revision. | Overall review confirms final artifacts still satisfy accepted architecture and policy. |
| `record-specialized-task-implementation-acceptance` | Evidence of human acceptance for the exact reviewed specialized task-system implementation revision. | `conduct-overall-task-system-review` | Evidence of human acceptance for the exact reviewed specialized task-system implementation revision. | Overall review consumes exact implementation acceptance evidence. |
| `record-specialized-task-verification-acceptance` | Evidence of human acceptance for the exact reviewed specialized task-system verification revision. | `conduct-overall-task-system-review` | Evidence of human acceptance for the exact reviewed specialized task-system verification revision. | Overall review consumes exact verification acceptance evidence. |
| `conduct-overall-task-system-review` | Overall specialized task-system review findings and technical outcome. | `reconcile-and-rereview-overall-task-system` | Overall specialized task-system review findings and technical outcome. | Cross-cutting findings must be reconciled and the exact set re-reviewed. |
| `reconcile-and-rereview-overall-task-system` | Final reviewed specialized task-system artifact set with no unresolved must-fix findings. | `record-final-task-system-acceptance` | Final reviewed specialized task-system artifact set with no unresolved must-fix findings. | The final human decision is requested only for the exact overall-reviewed artifact set. |
