<!-- Generated from specs/json/tasks/development/task-specialization/index.json. -->

# Transition the complete Task family to Bootstrap

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/development/task-specialization/index.json`](../../../../specs/json/tasks/development/task-specialization/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/development/task-specialization/index.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.development-task-specialization`
- Document version: `0.3.0`
- Status: **Draft**
- Source SHA-256: `f91e74dee51b334ea5dd97b99a5a7b3e6f4f4b29508ffca8adb24b0eff9d2f29`

## Purpose

Coordinate compatibility-preserving transfer of the complete Task-family vertical slice to the exact Bootstrap replacement plan at https://github.com/eragasa/projectkoios-bootstrap.git revision a8db8406d16d29380f16151881edb2c7993d83e8, authoritative path specs/json/tasks/pi-agent-console-mvp.json, document projectkoios.tasks.pi-agent-console-mvp, task migrate-task-family-to-bootstrap, without marking this document Superseded or retiring current Python and TypeScript surfaces before structured replacement evidence and migration gates are complete.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.development-task-specialization#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `task-document-schema` | specs/json/tasks/schema/v0/schema.json | `395241e4dcf85f8d8fe1329d38046dddc8c1710991832f1a2f39652e1bf3c2a8` | 6891 |
| `task-architecture` | specs/json/architecture/projectkoios/tasks/index.json | `e6b38c27ee0da894a2ae38524b2f549e25232b3821f95afdbc9630b0f2ac657b` | 8146 |
| `task-semantics` | src/python/projectkoios/tasks/docs/index.py | `69a64055a5973613139a09945e1621f49ac4cf79b70aaa0a37b85d66bf2b4f00` | 46313 |
| `task-validator` | src/python/projectkoios/tasks/docs/validator.py | `473d33e3df304eb1839a3f16c27dc4fea183afcbf7e14b1b9b84ff76ac4669e3` | 5117 |
| `python-code-policy` | specs/json/policy/python/code.json | `1bc5ea7ea1196240b7734d37d1e99261d349ecf073592b6dbcc23cffc1158780` | 99087 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `f88b31f7bc32a01f58621137b78b1127008cd469d3c9470d1ed8946af2e429ed` | 28059 |
| `continuity-and-authorization-policy` | specs/json/policy/tasks/continuity-and-handoff.json | `20dd5223b59ca2fdde8a86ae2c9a87bef023069a6d5b568d386fde5bb90fb8a8` | 17104 |
| `product-architecture` | specs/json/architecture/_system/product/index.json | `fef9f88f65d34e86d9c0d30597370e90563910c3af24d6213a846b47b8e11b2b` | 3808 |

## Tasks

### `coordinate-task-family-transition` — Coordinate the complete Task-family transition

Preserve current compatibility while coordinating transfer of the complete Task-family vertical slice to one Bootstrap-owned harness-independent Python API under the exact published replacement plan.

- Value: `task-family-transition-integrity`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-architecture` (Current Tasks ownership and planned-transfer architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Current mothership Tasks schema, combined DevelopmentTask semantics, validators, renderers, fixtures, Python and TypeScript package surfaces, and direct projectkoios consumers.
- Bootstrap replacement: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision a8db8406d16d29380f16151881edb2c7993d83e8, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id migrate-task-family-to-bootstrap.

#### Outputs

- Reviewed Task-family transition and compatibility evidence authorizing a later exact Superseded decision.

#### Changes

- Review owner routing and repository instructions before implementation.
- Publish an exact revision-specific mothership provider-surface and direct self-consumer manifest without claiming external consumer knowledge or absence.
- Review Bootstrap-coordinated aggregate inventory evidence supplied and verified by each consumer owner at an exact revision.
- Prove one-way package dependency direction and absence of import cycles.
- Define the generic Task contract and deterministic extraction mapping from current compatibility evidence, then implement it directly in Bootstrap alongside its specializations.
- Add structured external replacement-reference support before using Superseded status.
- Preserve current Python and TypeScript compatibility throughout shared-fixture, schema, source, and owner-verified consumer migration.
- Mark this plan Superseded and retire legacy surfaces only after all gates are reviewed and authorized.

#### Acceptance

- The exact Bootstrap replacement route remains repository-, revision-, path-, document-, and task-specific.
- The mothership provider manifest is limited to mothership-owned surfaces and direct projectkoios consumers; Bootstrap coordinates aggregate consumer attestations.
- Each external repository owner verifies consumer, non-consumer, unknown, or inaccessible disposition at an exact revision, and unresolved evidence remains a retirement stop condition.
- The complete final Task family is consumed through one Bootstrap-owned Python API rather than coordinated imports from mothership base types and Bootstrap specializations.
- No new mothership generic Task source, package, import surface, or public export is introduced during transition.
- General mothership serialization, generic document foundations, and product architecture remain outside the transfer.
- Current Python and TypeScript surfaces remain supported until deterministic migration and reviewed exact producer-and-consumer evidence are complete.
- This Draft document is not marked Superseded by the planning change itself.

#### Non-goals

- Change source code, schemas, fixtures, declarations, package exports, pins, or consumers in this planning revision.
- Create duplicate active specialization implementation plans.
- Add new independent TypeScript specialization semantics.
- Treat a published replacement plan as completed migration or retirement authority.
- Authorize commit, push, merge, release, publication, or deletion.

### `review-task-family-owner-routing` — Review Task-family owner routing and instructions

Review and accept repository-map and owner-instruction changes that assign the complete reusable Task family to Bootstrap while retaining general mothership foundations and architecture authority.

- Value: `task-family-owner-routing`
- Estimated size: `small`
- Requirements bindings: `task-architecture` (Current Tasks ownership and planned-transfer architecture), `product-architecture` (Product and cross-repository architecture authority), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries)

#### Inputs

- Bootstrap replacement: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision a8db8406d16d29380f16151881edb2c7993d83e8, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id migrate-task-family-to-bootstrap.
- Current product architecture, repository instructions, and task ownership architecture.

#### Outputs

- Reviewed owner-map and instruction revision assigning the complete Task family to Bootstrap.

#### Changes

- Update owner routing before source migration begins.
- Assign Task, DevelopmentTask, ArchitectureTask, ImplementationTask, bindings, graph primitives, schemas, task-specific validation and rendering, fixtures, and migration contracts to Bootstrap.
- Retain general serialization, generic document foundations, and cross-repository architecture authority in the mothership.
- Require the Bootstrap task package to remain independent of application-runtime modules.

#### Acceptance

- One explicit owner exists for the complete canonical Task family.
- The routing avoids a permanent split base/specialization API.
- Application ownership does not make FastAPI, Pi, Git, apartment, or browser modules dependencies of reusable task semantics.

#### Non-goals

- Move source before routing is reviewed.
- Transfer unrelated document families or product architecture.
- Treat owner-map review as implementation or migration authorization.

### `inventory-mothership-task-family-provider-surfaces` — Inventory mothership Task-family provider surfaces

Produce an exact revision-specific manifest of mothership-owned Task-family provider surfaces and direct projectkoios consumers without asserting external repository consumer state or absence.

- Value: `task-family-provider-manifest`
- Estimated size: `medium`
- Requirements bindings: `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries)

#### Inputs

- Current mothership Python and TypeScript task implementation, package surfaces, and exact projectkoios revision.

#### Outputs

- Exact revision-specific mothership Task-family provider-surface and direct self-consumer manifest.

#### Changes

- Inventory Python and TypeScript source, canonical and public imports, package subpaths, schema paths and URLs, validators, renderers, fixtures, generated Markdown, declarations, committed distributions, wire formats, and exact pins owned by projectkoios.
- Inventory direct projectkoios consumers and internal generation, validation, test, package, and documentation dependencies at the exact manifest revision.
- Record exact paths, names, representations, compatibility obligations, and migration or retention treatment for each producer surface.
- Identify external-consumer discovery candidates only as non-authoritative handoff evidence for Bootstrap coordination; do not record consumer, non-consumer, or absence disposition for another repository.

#### Acceptance

- The provider manifest is bound to an exact forty-character mothership revision and accounts for every current canonical Python import and public TypeScript package subpath.
- Schema URLs and paths, source and declaration names, fixture and generated-artifact contracts, canonical wire representations, and direct projectkoios consumers are explicit.
- The manifest makes no claim that an external repository is a consumer, non-consumer, inaccessible, or absent.
- No source, schema, fixture, declaration, package export, pin, consumer, or generated document changes as a side effect of inventory.

#### Non-goals

- Create or publish an aggregate cross-repository consumer inventory from the provider repository.
- Declare another repository a non-consumer because central search found no match.
- Change imports, pins, lockfiles, schemas, fixtures, declarations, exports, or consumers.
- Assume private, dirty, inaccessible, ambiguous, or dynamic consumers do not exist.

### `review-owner-verified-task-family-consumer-inventory` — Review the owner-verified Task-family consumer inventory

Review the exact mothership provider manifest together with the Bootstrap-coordinated, per-owner revision-specific consumer attestations so downstream topology, compatibility, and migration work uses authoritative producer evidence without making the provider authoritative for external consumers.

- Value: `owner-verified-consumer-evidence`
- Estimated size: `medium`
- Requirements bindings: `task-architecture` (Provider, coordinator, and consumer-owner inventory authority boundaries), `continuity-and-authorization-policy` (Owner verification, explicit unknowns, and retirement stop conditions), `product-architecture` (Cross-repository coordination authority and repository ownership)

#### Inputs

- Exact revision-specific mothership Task-family provider-surface and direct self-consumer manifest.
- Bootstrap output: An owner-verified revision-specific Task-family consumer inventory with explicit unknowns and stop conditions. Exact coordinator: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision a8db8406d16d29380f16151881edb2c7993d83e8, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id coordinate-task-family-consumer-inventory.
- External evidence supplied by consumer owners at exact revisions, including consumer, non-consumer, unknown, and inaccessible attestations.

#### Outputs

- Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions.

#### Changes

- Verify that the provider manifest and Bootstrap aggregate identify exact repository identities, forty-character revisions, surfaces, representations, evidence locators, and migration or retention treatment.
- Treat provider or coordinator search as discovery only and accept external consumer disposition only from the responsible repository owner at the exact attested revision.
- Differentiate duplicate worktree evidence from distinct revision consumers and preserve dirty, private, inaccessible, ambiguous, dynamic, or owner-unverified evidence as explicit stop conditions.
- Produce the reviewed exact producer-and-consumer input used by dependency, compatibility, source-migration, and consumer-migration tasks.

#### Acceptance

- Every producer surface has a provider-owned exact manifest record and an owner-verified external disposition or explicit unresolved stop condition in the Bootstrap aggregate.
- No external repository is declared a consumer or non-consumer solely from mothership or coordinator search.
- Every accepted consumer or non-consumer disposition names the consumer owner, canonical repository identity, exact revision, evidence, and migration or retention treatment.
- Unknown, inaccessible, private, dirty, ambiguous, or owner-unverified evidence remains visible and blocks retirement claims.
- The reviewed inventory does not claim migration, compatibility, or retirement is complete.

#### Non-goals

- Make projectkoios authoritative for external consumer state.
- Create an internal dependency edge to the external Bootstrap coordination task.
- Infer absence from package-name search, primary-checkout-only inspection, generated-file omission, or lack of local access.
- Change consumer repositories, task status, package exports, schemas, source, pins, or lockfiles.

### `prove-task-family-dependency-direction` — Prove one-way Task-family dependency direction

Define and verify a package topology in which the complete Bootstrap-owned Task API consumes only stable lower-level foundations and introduces no cycle or coordinated two-package task API.

- Value: `task-family-dependency-integrity`
- Estimated size: `medium`
- Requirements bindings: `task-architecture` (Current Tasks ownership and planned-transfer architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed owner-map and instruction revision assigning the complete Task family to Bootstrap.
- Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions.

#### Outputs

- Reviewed one-way dependency and no-cycle proof for the complete Task-family package.

#### Changes

- Map Python and TypeScript imports, package dependencies, schema ownership, renderer dependencies, and consumer directions.
- Prove that mothership runtime packages do not import Bootstrap task code and that Bootstrap task semantics do not import application-runtime modules.
- Define how required stable serialization and generic document foundations are consumed without exposing a second task API.

#### Acceptance

- No Python or package dependency cycle exists.
- Consumers import the complete Task family from one canonical API after migration.
- Generic mothership foundations do not re-export or shadow Bootstrap task specializations.

#### Non-goals

- Implement package moves.
- Permit a permanent mothership Task base plus Bootstrap specialization split.
- Treat diagram review alone as import proof.

### `define-generic-task-contract` — Define the generic Task contract

Define the harness-independent generic Task fields, invariants, graph semantics, and deterministic extraction mapping from the current combined DevelopmentTask compatibility baseline without adding a new mothership public implementation.

- Value: `generic-task-contract`
- Estimated size: `medium`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Reviewed owner-map and instruction revision assigning the complete Task family to Bootstrap.
- Reviewed one-way dependency and no-cycle proof for the complete Task-family package.
- Current combined DevelopmentTask semantics and accepted specialization requirements.

#### Outputs

- Reviewed generic Task contract, invariants, and deterministic extraction mapping.

#### Changes

- Identify domain-neutral Task identity, inputs, outputs, source bindings, decomposition, dependency, and collection semantics in the current combined model.
- Define exact invariants, schema intent, fixture cases, and deterministic mapping from combined DevelopmentTask records to the future generic Task representation.
- Keep development-phase, review-gate, ArchitectureTask, and ImplementationTask semantics outside the generic contract.
- Bind the contract and mapping to exact compatibility evidence without creating source modules, packages, imports, or exports.

#### Acceptance

- The contract is harness-independent and contains no FastAPI, Pi, Git, browser, apartment, or development-phase assumptions.
- Generic Task is implemented directly in the Bootstrap-owned complete Task family alongside its specializations.
- No new mothership generic Task source, package, import surface, or public export is created.
- No current compatibility export is removed or redirected by contract definition alone.

#### Non-goals

- Implement generic Task in the mothership.
- Publish a temporary or permanent split Task API.
- Implement Bootstrap source in this contract task.
- Retire the current combined DevelopmentTask.

### `add-structured-external-replacement-references` — Add structured external replacement references

Define a reviewed Tasks schema, model, validator, and renderer revision that can validate an exact external replacement before a document becomes Superseded.

- Value: `task-replacement-reference-integrity`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Bootstrap replacement: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision a8db8406d16d29380f16151881edb2c7993d83e8, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id migrate-task-family-to-bootstrap.
- Current closed Tasks schema and Python and TypeScript task models.

#### Outputs

- Reviewed structured external replacement-reference schema, model, validation, and rendering candidate.

#### Changes

- Define exact repository, full revision, document path, document ID, and optional replacement task ID fields.
- Require the reference when status is Superseded and reject incomplete, malformed, or ambiguous replacements.
- Implement equivalent Python and current TypeScript compatibility behavior while that mirror remains supported.
- Render the replacement route deterministically from authoritative JSON.

#### Acceptance

- Superseded status cannot validate without a complete exact replacement reference.
- The exact Bootstrap replacement route reconstructs and renders without relying on Markdown as authority.
- Existing Draft and Accepted documents remain compatible under the reviewed schema migration.

#### Non-goals

- Mark this document Superseded in the same candidate merely because support exists.
- Copy the external Bootstrap task document into the mothership.
- Use an unvalidated free-text route as replacement evidence.

### `preserve-current-task-family-compatibility` — Preserve current Python and TypeScript compatibility

Define and verify continued support for current mothership task surfaces throughout the staged transition.

- Value: `task-family-compatibility`
- Estimated size: `medium`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries)

#### Inputs

- Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions.

#### Outputs

- Reviewed compatibility support plan for current Python and TypeScript task surfaces.

#### Changes

- Freeze the current Python combined DevelopmentTask and TypeScript package surfaces as migration inputs.
- Define compatibility windows, consumer treatments, fixture expectations, exact Git pin handling, and stop conditions.
- Prohibit new independent TypeScript specialization semantics while preserving current exports, declarations, fixtures, schemas, and validators.

#### Acceptance

- Existing authoritative JSON continues to validate and render identically before explicit schema migration.
- No current Python or TypeScript consumer is silently broken.
- Compatibility retirement requires exact consumer evidence and separate authorization.

#### Non-goals

- Add new TypeScript Task-family design.
- Remove or rename exports.
- Change published wire bytes without a reviewed migration.

### `establish-task-family-fixture-parity` — Establish shared Task-family fixture parity

Prove schema, semantic, graph, rendering, and compatibility behavior across the reviewed generic Task contract, current surfaces, and Bootstrap migration candidate.

- Value: `task-family-parity`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Reviewed generic Task contract, invariants, and deterministic extraction mapping.
- Reviewed compatibility support plan for current Python and TypeScript task surfaces.

#### Outputs

- Reviewed shared fixture and parity evidence for current and replacement Task-family behavior.

#### Changes

- Define language-independent fixtures for generic and specialized records, bindings, graph relations, validation failures, deterministic rendering, and migration cases.
- Compare canonical mappings, schema outcomes, graph invariants, rendered output, and compatibility wire behavior.
- Bind parity results to exact mothership, Bootstrap, fixture, and schema revisions.

#### Acceptance

- Shared fixtures prove required semantics rather than only type shape.
- Negative fixtures cover duplicate identities, unresolved references, cycles, malformed replacement routes, and stale migration evidence.
- Parity gaps remain stop conditions for source or consumer migration.

#### Non-goals

- Treat fixture parity as human acceptance or retirement authorization.
- Require new TypeScript specialization semantics.
- Reconstruct authoritative JSON from Markdown.

### `define-deterministic-task-family-migration` — Define deterministic Task-family source and schema migration

Define the one-way deterministic migration from current combined mothership documents and source boundaries to the complete Bootstrap-owned Task API.

- Value: `task-family-deterministic-migration`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-architecture` (Current Tasks ownership and planned-transfer architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `task-validator` (Current configured validation and source-evidence boundary), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules)

#### Inputs

- Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions.
- Reviewed one-way dependency and no-cycle proof for the complete Task-family package.
- Reviewed generic Task contract, invariants, and deterministic extraction mapping.
- Reviewed structured external replacement-reference schema, model, validation, and rendering candidate.
- Reviewed shared fixture and parity evidence for current and replacement Task-family behavior.

#### Outputs

- Reviewed deterministic Task-family source, schema, and document migration contract.

#### Changes

- Define field ownership and deterministic conversion from combined DevelopmentTask documents to generic and specialized records.
- Preserve authoritative JSON source identity, source order, exact evidence, graph meaning, and generated-output derivation.
- Define rollback, idempotence, version, compatibility, and failure behavior without numbered prototype duplication.
- Map the generic Task contract and complete source transfer directly into one Bootstrap-owned package.

#### Acceptance

- Migration never reconstructs JSON from generated Markdown.
- Equivalent inputs produce deterministic outputs and repeated migration is controlled explicitly.
- No source is retired before replacement validation, parity, and consumer treatment pass.
- The contract produces one complete Bootstrap consumer API, not coordinated imports from both repositories.

#### Non-goals

- Execute migration in this planning task.
- Discard source evidence or graph semantics.
- Retain parallel canonical models after migration completion.

### `implement-bootstrap-task-family` — Implement the complete Bootstrap Task family

Implement the exact published Bootstrap replacement task so generic and specialized semantics, schemas, validators, renderers, fixtures, and migration contracts form one harness-independent Python package.

- Value: `bootstrap-task-family-implementation`
- Estimated size: `large`
- Requirements bindings: `task-architecture` (Current Tasks ownership and planned-transfer architecture), `task-semantics` (Current combined DevelopmentTask and graph semantics), `python-code-policy` (Python ownership, inheritance, helper, and canonical replacement rules), `python-testing-policy` (Mapped test and reviewable evidence rules), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed owner-map and instruction revision assigning the complete Task family to Bootstrap.
- Reviewed generic Task contract, invariants, and deterministic extraction mapping.
- Reviewed shared fixture and parity evidence for current and replacement Task-family behavior.
- Reviewed deterministic Task-family source, schema, and document migration contract.
- Bootstrap replacement: repository https://github.com/eragasa/projectkoios-bootstrap.git, revision a8db8406d16d29380f16151881edb2c7993d83e8, path specs/json/tasks/pi-agent-console-mvp.json, document_id projectkoios.tasks.pi-agent-console-mvp, task_id migrate-task-family-to-bootstrap.

#### Outputs

- Reviewed Bootstrap-owned complete Task-family candidate with one canonical consumer API.

#### Changes

- Implement generic Task directly from the reviewed contract in the Bootstrap-owned package boundary.
- Implement DevelopmentTask, ArchitectureTask, and ImplementationTask as specializations in Bootstrap Python.
- Co-locate bindings, graph primitives, schemas, task-specific validation and rendering, fixtures, and migration support.
- Keep the package independent of Bootstrap application-runtime modules and add no new independent TypeScript specialization semantics.

#### Acceptance

- The complete family is imported through one Bootstrap-owned API.
- Package imports follow the reviewed one-way dependency proof.
- Shared fixtures and migration tests pass at exact revisions.
- Current mothership surfaces remain available until consumer migration and retirement gates complete.

#### Non-goals

- Make FastAPI, Pi, Git, apartment, or browser code part of reusable Task semantics.
- Retire mothership compatibility surfaces immediately.
- Create a second active canonical implementation.

### `migrate-task-family-consumers` — Migrate exact Task-family consumers

Migrate every inventoried consumer to the complete Bootstrap-owned Task API or an explicitly accepted compatibility treatment.

- Value: `task-family-consumer-migration`
- Estimated size: `large`
- Requirements bindings: `task-architecture` (Current Tasks ownership and planned-transfer architecture), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed Bootstrap-owned complete Task-family candidate with one canonical consumer API.
- Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions.
- Reviewed compatibility support plan for current Python and TypeScript task surfaces.

#### Outputs

- Reviewed exact consumer migration and compatibility evidence.

#### Changes

- Update consumer imports, exact pins, lockfiles, schemas, generated types, fixtures, and wire assumptions under each owner repository.
- Run consumer-specific tests, package checks, browser or Node checks, and exact-Git installation evidence as applicable.
- Record retained compatibility obligations and unresolved consumers as stop conditions.

#### Acceptance

- Every exact consumer has migrated or has an explicitly accepted compatibility treatment.
- No consumer combines mothership Task base types with Bootstrap specializations.
- Unknown, inaccessible, failing, or stale consumers block retirement.

#### Non-goals

- Bulk-edit consumers without owner authorization.
- Assume package-private means consumer-free.
- Treat a single smoke test as complete compatibility proof.

### `supersede-plan-and-retire-legacy-surfaces` — Supersede the mothership plan and retire legacy surfaces

Mark this transition plan Superseded with the exact structured Bootstrap replacement and retire legacy mothership surfaces only after all compatibility evidence and authorizations are complete.

- Value: `task-family-legacy-retirement`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current closed Tasks document contract), `task-architecture` (Current Tasks ownership and planned-transfer architecture), `task-validator` (Current configured validation and source-evidence boundary), `python-testing-policy` (Mapped test and reviewable evidence rules), `continuity-and-authorization-policy` (Review, human input, handoff, and explicit authorization boundaries), `product-architecture` (Product and cross-repository architecture authority)

#### Inputs

- Reviewed structured external replacement-reference schema, model, validation, and rendering candidate.
- Reviewed Bootstrap-owned complete Task-family candidate with one canonical consumer API.
- Reviewed exact consumer migration and compatibility evidence.
- Reviewed shared fixture and parity evidence for current and replacement Task-family behavior.

#### Outputs

- Superseded mothership transition plan with exact replacement evidence and separately authorized legacy retirement.

#### Changes

- Populate the structured replacement reference with the exact Bootstrap repository, full revision, path, document ID, and task ID.
- Change status from Draft to Superseded only in the correlated reviewed revision.
- Retire obsolete Python and TypeScript surfaces, schemas, fixtures, declarations, exports, and compatibility code only when no accepted consumer treatment requires them.
- Regenerate Markdown from authoritative JSON and preserve history through Git rather than tombstones.

#### Acceptance

- Superseded status validates only with exact replacement evidence.
- The exact replacement is published, complete, and independently consumable.
- All known consumers are migrated or covered by accepted compatibility treatment.
- Parity, migration, package, rendering, and consumer checks pass before retirement.
- Retirement has separate owner authorization and does not follow automatically from status change.

#### Non-goals

- Mark the plan Superseded during this planning revision.
- Delete current surfaces before migration evidence is complete.
- Use generated Markdown as replacement authority.
- Infer release or publication authorization from technical review.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `coordinate-task-family-transition` | `review-task-family-owner-routing` | Establishes reviewed ownership before implementation. |
| `coordinate-task-family-transition` | `inventory-mothership-task-family-provider-surfaces` | Provides the exact mothership provider-surface and direct self-consumer manifest. |
| `coordinate-task-family-transition` | `review-owner-verified-task-family-consumer-inventory` | Reviews the provider manifest with Bootstrap-coordinated, per-owner consumer attestations and explicit stop conditions. |
| `coordinate-task-family-transition` | `prove-task-family-dependency-direction` | Proves one-way package topology and no cycles. |
| `coordinate-task-family-transition` | `define-generic-task-contract` | Defines generic Task semantics and extraction mapping without creating a temporary mothership API. |
| `coordinate-task-family-transition` | `add-structured-external-replacement-references` | Makes eventual Superseded status validator-visible and exact. |
| `coordinate-task-family-transition` | `preserve-current-task-family-compatibility` | Keeps current Python and TypeScript surfaces supported during transition. |
| `coordinate-task-family-transition` | `establish-task-family-fixture-parity` | Provides cross-revision semantic and compatibility evidence. |
| `coordinate-task-family-transition` | `define-deterministic-task-family-migration` | Defines deterministic source and schema migration. |
| `coordinate-task-family-transition` | `implement-bootstrap-task-family` | Implements the complete replacement family under one API. |
| `coordinate-task-family-transition` | `migrate-task-family-consumers` | Moves every exact consumer or records accepted compatibility treatment. |
| `coordinate-task-family-transition` | `supersede-plan-and-retire-legacy-surfaces` | Performs final exact supersession and separately authorized retirement. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `review-task-family-owner-routing` | Reviewed owner-map and instruction revision assigning the complete Task family to Bootstrap. | `prove-task-family-dependency-direction` | Reviewed owner-map and instruction revision assigning the complete Task family to Bootstrap. | Dependency proof must follow accepted ownership. |
| `inventory-mothership-task-family-provider-surfaces` | Exact revision-specific mothership Task-family provider-surface and direct self-consumer manifest. | `review-owner-verified-task-family-consumer-inventory` | Exact revision-specific mothership Task-family provider-surface and direct self-consumer manifest. | The reviewed aggregate must start from the provider-owned exact surface and direct self-consumer manifest before accepting per-owner external attestations. |
| `review-owner-verified-task-family-consumer-inventory` | Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions. | `prove-task-family-dependency-direction` | Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions. | Dependency proof requires exact current surfaces and consumers. |
| `review-task-family-owner-routing` | Reviewed owner-map and instruction revision assigning the complete Task family to Bootstrap. | `define-generic-task-contract` | Reviewed owner-map and instruction revision assigning the complete Task family to Bootstrap. | Generic contract definition must follow accepted ownership and must not create a mothership implementation API. |
| `prove-task-family-dependency-direction` | Reviewed one-way dependency and no-cycle proof for the complete Task-family package. | `define-generic-task-contract` | Reviewed one-way dependency and no-cycle proof for the complete Task-family package. | The generic contract and mapping must fit the final one-package no-cycle topology. |
| `review-owner-verified-task-family-consumer-inventory` | Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions. | `preserve-current-task-family-compatibility` | Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions. | Compatibility support must account for every exact surface and consumer. |
| `define-generic-task-contract` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | `establish-task-family-fixture-parity` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | Parity fixtures exercise the reviewed generic contract and extraction mapping. |
| `preserve-current-task-family-compatibility` | Reviewed compatibility support plan for current Python and TypeScript task surfaces. | `establish-task-family-fixture-parity` | Reviewed compatibility support plan for current Python and TypeScript task surfaces. | Parity must preserve current compatibility obligations. |
| `review-owner-verified-task-family-consumer-inventory` | Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions. | `define-deterministic-task-family-migration` | Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions. | Migration design must cover exact sources and consumers. |
| `prove-task-family-dependency-direction` | Reviewed one-way dependency and no-cycle proof for the complete Task-family package. | `define-deterministic-task-family-migration` | Reviewed one-way dependency and no-cycle proof for the complete Task-family package. | Migration must produce the reviewed package topology. |
| `define-generic-task-contract` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | `define-deterministic-task-family-migration` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | Migration derives generic semantics from the reviewed contract without a temporary mothership API. |
| `add-structured-external-replacement-references` | Reviewed structured external replacement-reference schema, model, validation, and rendering candidate. | `define-deterministic-task-family-migration` | Reviewed structured external replacement-reference schema, model, validation, and rendering candidate. | Migration must carry exact replacement evidence. |
| `establish-task-family-fixture-parity` | Reviewed shared fixture and parity evidence for current and replacement Task-family behavior. | `define-deterministic-task-family-migration` | Reviewed shared fixture and parity evidence for current and replacement Task-family behavior. | Migration proceeds only with correlated semantic evidence. |
| `review-task-family-owner-routing` | Reviewed owner-map and instruction revision assigning the complete Task family to Bootstrap. | `implement-bootstrap-task-family` | Reviewed owner-map and instruction revision assigning the complete Task family to Bootstrap. | Bootstrap implementation requires reviewed ownership. |
| `define-deterministic-task-family-migration` | Reviewed deterministic Task-family source, schema, and document migration contract. | `implement-bootstrap-task-family` | Reviewed deterministic Task-family source, schema, and document migration contract. | The replacement implementation follows the reviewed migration contract. |
| `implement-bootstrap-task-family` | Reviewed Bootstrap-owned complete Task-family candidate with one canonical consumer API. | `migrate-task-family-consumers` | Reviewed Bootstrap-owned complete Task-family candidate with one canonical consumer API. | Consumers need the complete replacement API before migration. |
| `review-owner-verified-task-family-consumer-inventory` | Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions. | `migrate-task-family-consumers` | Reviewed exact Task-family producer-and-consumer inventory with explicit unknowns and retirement stop conditions. | Consumer migration must cover the exact inventory. |
| `preserve-current-task-family-compatibility` | Reviewed compatibility support plan for current Python and TypeScript task surfaces. | `migrate-task-family-consumers` | Reviewed compatibility support plan for current Python and TypeScript task surfaces. | Migration must honor accepted compatibility windows. |
| `add-structured-external-replacement-references` | Reviewed structured external replacement-reference schema, model, validation, and rendering candidate. | `supersede-plan-and-retire-legacy-surfaces` | Reviewed structured external replacement-reference schema, model, validation, and rendering candidate. | Final Superseded status requires structured exact replacement evidence. |
| `implement-bootstrap-task-family` | Reviewed Bootstrap-owned complete Task-family candidate with one canonical consumer API. | `supersede-plan-and-retire-legacy-surfaces` | Reviewed Bootstrap-owned complete Task-family candidate with one canonical consumer API. | The replacement must exist before supersession. |
| `migrate-task-family-consumers` | Reviewed exact consumer migration and compatibility evidence. | `supersede-plan-and-retire-legacy-surfaces` | Reviewed exact consumer migration and compatibility evidence. | Legacy retirement requires complete consumer treatment. |
| `establish-task-family-fixture-parity` | Reviewed shared fixture and parity evidence for current and replacement Task-family behavior. | `supersede-plan-and-retire-legacy-surfaces` | Reviewed shared fixture and parity evidence for current and replacement Task-family behavior. | Final supersession requires semantic and compatibility parity. |
| `define-generic-task-contract` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | `implement-bootstrap-task-family` | Reviewed generic Task contract, invariants, and deterministic extraction mapping. | Bootstrap implements generic Task directly from the reviewed contract without introducing a mothership API. |
| `establish-task-family-fixture-parity` | Reviewed shared fixture and parity evidence for current and replacement Task-family behavior. | `implement-bootstrap-task-family` | Reviewed shared fixture and parity evidence for current and replacement Task-family behavior. | Bootstrap implementation is gated by reviewed semantic and compatibility fixtures. |
