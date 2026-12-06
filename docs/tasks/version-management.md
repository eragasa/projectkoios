<!-- Generated from specs/json/tasks/version-management.json. -->

# Establish version governance and management tooling

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/version-management.json`](../../specs/json/tasks/version-management.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/version-management.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.version-management`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `8f2b5b5e894ea7f9fe3608ce9723a7157ce65c69b6c56dffd4e43823e4822846`

## Purpose

Define authoritative versioning policy across Project Koios version surfaces and provide a deterministic tool for validating and applying separately authorized version changes without granting release authority.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.version-management#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `package-metadata` | pyproject.toml | `e48133155c256f656792bab8261f495dcd6137b7496e73b0e469571525be4f5d` | 1211 |
| `public-project-record` | public/project-catalog.json | `9f865563f3c95f5c878215c26a01ca127dac9b58678a46004f03f04983465338` | 4864 |
| `contract-governance` | docs/policies/contracts.md | `4addd98ef5ede614129ef1f38807a80db24a6f49d07a8e2b216566ab8d05716f` | 10626 |
| `prototype-persistence-policy` | specs/json/policy/python/code.json | `1bc5ea7ea1196240b7734d37d1e99261d349ecf073592b6dbcc23cffc1158780` | 99087 |
| `schema-catalog` | schemas/catalog.json | `d79c5e7b8bd715a38fe850cab04dd99c39caead7574e22603d73cde2ac8c0cac` | 2171 |
| `document-family-configuration` | specs/json/document-families/configuration.json | `a1d5e266dacd267ff26cb641635c32cf2c6f30f9399bd6fd54d317b5e2454055` | 796 |
| `policy-family-root` | specs/json/policy/policy.json | `40ef3e7c27ed9f908b0479a4e40c8d078e024b592af9bbaa1eb9579b3096c386` | 2060 |
| `continuity-and-authorization-policy` | specs/json/policy/tasks/continuity-and-handoff.json | `20dd5223b59ca2fdde8a86ae2c9a87bef023069a6d5b568d386fde5bb90fb8a8` | 17104 |
| `development-task-specialization-plan` | specs/json/tasks/development/task-specialization/index.json | `395ed955189e23f18675e419424f42e75b9f348e8d032c3f5b4ae1e12e08d1a8` | 37830 |

## Tasks

### `establish-version-governance-and-tooling` — Establish version governance and management tooling

Provide one reviewed policy and one deterministic management boundary for Project Koios version identities, compatibility decisions, controlled updates, and verification.

- Value: `version-integrity`
- Estimated size: `large`
- Requirements bindings: `package-metadata` (Current package version metadata), `public-project-record` (Current public record version evidence), `contract-governance` (Current cross-repository contract version guidance), `prototype-persistence-policy` (Durability-boundary and migration requirements), `schema-catalog` (Current schema identity and version inventory), `document-family-configuration` (Configured authoritative Policy family), `policy-family-root` (Current recursive Policy collection authority), `continuity-and-authorization-policy` (Explicit authorization and external-action boundaries), `development-task-specialization-plan` (Separately owned generic and specialized task-system capability plan)

#### Inputs

- Current package, public-record, contract, schema, and document version evidence.
- Current JSON-first Policy family configuration and root collection.
- Current prototype-persistence and durability-boundary rules.
- Accepted generic and specialized task semantics when that separately planned capability becomes available.

#### Outputs

- Reviewed version-governance policy, management tool, and mapped verification evidence.

#### Changes

- Inventory distinct version surfaces and their semantic owners.
- Define authoritative versioning, compatibility, migration, and approval policy.
- Implement deterministic validation and separately authorized version-update tooling.
- Bind policy and tool behavior to mapped tests and repository commands.

#### Acceptance

- Every managed version surface has an explicit identity, owner, durability boundary, bump rule, compatibility meaning, and approval authority.
- The policy distinguishes package, contract, schema, semantic-document, public-record, artifact, and release versions rather than silently treating them as one counter.
- The tool validates current state and produces a deterministic dry-run plan before applying any authorized update.
- The tool cannot commit, push, tag, publish, release, or choose a compatibility classification on behalf of a human authority.
- Authoritative Policy JSON, generated Markdown, implementation, and mapped verification remain current together.

#### Non-goals

- Immediately renumber existing versions or declare a stable release.
- Create one global version that erases independently owned compatibility boundaries.
- Grant release, publication, migration, scheduling, or execution authority.
- Replace Git history, owner-repository review, or human compatibility decisions.
- Define generic Task, DevelopmentTask, ArchitectureTask, ImplementationTask, task-collection, or review-gate semantics.

### `inventory-version-surfaces` — Inventory version surfaces and authority boundaries

Identify every maintained version identity, what it versions, who owns it, which consumers observe it, and whether an external or irreplaceable durability boundary exists.

- Value: `version-visibility`
- Estimated size: `medium`
- Requirements bindings: `package-metadata` (Package version surface), `public-project-record` (Public record version surface), `contract-governance` (Contract version surface), `schema-catalog` (Schema version surfaces), `prototype-persistence-policy` (Durability classification rules)

#### Inputs

- Current package, public-record, contract, schema, and document version evidence.

#### Outputs

- Reviewed inventory of version identities, authorities, consumers, durability boundaries, and current update mechanisms.

#### Changes

- Enumerate package, contract, schema, document, public-record, artifact-format, repository-release, and cross-repository compatibility versions.
- Distinguish semantic versions from schema discriminators, document revisions, Git commits, tags, and lifecycle status.
- Record duplicate, ambiguous, stale, manually synchronized, or currently unmanaged version fields.
- Identify version surfaces owned outside this repository without copying their authority locally.

#### Acceptance

- Each inventory entry identifies the versioned subject, owner, authoritative source, consumers, durability state, and current update mechanism.
- The inventory identifies where no policy or automation currently exists.
- The inventory does not infer ownership or compatibility from matching numeric strings alone.

#### Non-goals

- Change a version while inventorying it.
- Treat package versions, contract versions, schema versions, and record versions as interchangeable.
- Inventory private operational state or unpublished credentials.

### `define-versioning-policy` — Define authoritative versioning policy

Define how each accepted version category is initialized, changed, reviewed, made compatible, migrated, deprecated, and related to immutable Git evidence.

- Value: `version-consistency`
- Estimated size: `large`
- Requirements bindings: `contract-governance` (Existing contract lifecycle and pre-release rules), `prototype-persistence-policy` (Existing canonical replacement and durability rules), `document-family-configuration` (Authoritative Policy source and output roots), `policy-family-root` (Recursive Policy collection registration)

#### Inputs

- Reviewed inventory of version identities, authorities, consumers, durability boundaries, and current update mechanisms.
- Current JSON-first Policy family configuration and root collection.

#### Outputs

- Authoritative JSON-first versioning policy and generated Markdown.

#### Changes

- Define version categories and prohibit accidental coupling between independent identities.
- Define initial-version, increment, compatibility, migration, deprecation, supersession, and retirement rules for each category.
- Define how pre-durability canonical replacement differs from post-durability versioned migration.
- Define human decision and review authority for stable releases and breaking compatibility changes.
- Register the policy beneath the recursive authoritative Policy collection.

#### Acceptance

- The policy states when semantic versioning applies and when another identity or revision mechanism applies instead.
- The policy defines whether and how package, contract, schema, document, public-record, artifact, and release versions relate.
- The policy requires explicit compatibility and migration evidence after an external, released, or irreplaceable durability boundary.
- The policy distinguishes lifecycle status, implementation status, publication status, and version identity.
- Generated Markdown is byte-current with authoritative Policy JSON.

#### Non-goals

- Declare every current format stable.
- Encode mutable execution status or release schedules in policy.
- Override version authority owned by another repository.

### `evaluate-open-source-version-tools` — Evaluate open-source version-management tools

Compare maintained open-source tools against Project Koios policy, version-surface, determinism, safety, licensing, and human-authorization requirements before selecting bounded adapters.

- Value: `open-source-reuse`
- Estimated size: `medium`
- Requirements bindings: `package-metadata` (Current Python packaging and tool environment), `contract-governance` (Required version and lifecycle semantics), `prototype-persistence-policy` (Durability and migration requirements tools must preserve), `continuity-and-authorization-policy` (Explicit authorization and external-action constraints)

#### Inputs

- Reviewed inventory of version identities, authorities, consumers, durability boundaries, and current update mechanisms.
- Authoritative JSON-first versioning policy and generated Markdown.
- Current open-source tool documentation, licenses, maintenance evidence, and security boundaries.

#### Outputs

- Reviewed open-source version-tool evaluation and adoption boundary.

#### Changes

- Evaluate uv version, Bump My Version, Hatch versioning, setuptools-scm, release-please, Changesets, and policy-validation tools where relevant.
- Compare exact-target support, dry-run behavior, dirty-state handling, multi-file updates, structural editing, correlated evidence, and deterministic output.
- Identify tools that infer increments from commits or perform commits, tags, pushes, publications, or releases by default.
- Record license, maintenance, dependency, extension, and supply-chain implications.
- Define which tools may be bounded adapters, which provide useful patterns only, and which are rejected.

#### Acceptance

- Every adopted component uses an OSI-approved open-source license and has a recorded upstream identity and version constraint.
- The evaluation distinguishes package-only tools from heterogeneous version-surface management.
- No adopted tool may infer a version transition or perform an external action without an explicit Project Koios boundary.
- The adoption boundary identifies unsupported requirements that remain owned by Project Koios tooling.
- Automated commit-message-driven version selection is rejected for the initial implementation.

#### Non-goals

- Adopt a tool solely because it has broad release automation.
- Treat proprietary hosting features as the core version-management engine.
- Install, configure, or execute a selected tool before the evaluation is reviewed.

### `define-owner-local-version-configuration` — Define owner-local version configuration

Define a repository-local declarative inventory for managed version surfaces without creating a central cross-repository version database or a fourth semantic document family.

- Value: `owner-local-control`
- Estimated size: `medium`
- Requirements bindings: `package-metadata` (Representative direct version source), `public-project-record` (Representative durable record version source), `schema-catalog` (Representative derived hash and byte correlations), `document-family-configuration` (Existing three-family configuration boundary)

#### Inputs

- Reviewed inventory of version identities, authorities, consumers, durability boundaries, and current update mechanisms.
- Authoritative JSON-first versioning policy and generated Markdown.
- Reviewed open-source version-tool evaluation and adoption boundary.

#### Outputs

- Owner-local version-surface configuration contract and representative configuration.

#### Changes

- Define stable surface identifiers, semantic owners, version categories, schemes, source selectors, durability states, and correlations.
- Define repository-relative path and exact-field selection without private or machine-bound paths.
- Define how adopted open-source adapters are selected per surface without transferring semantic authority to them.
- Define configuration validation and discovery within one repository checkout.
- Keep cross-repository discovery as links or bootstrap routing rather than writable central state.

#### Acceptance

- Each configured surface identifies exactly one owner, authoritative field, category, scheme, and durability classification.
- Configuration distinguishes directly managed values from derived evidence, external owner surfaces, and unmanaged observations.
- Selectors resolve structurally or through exact bounded patterns and reject ambiguous matches.
- Configuration remains owner-local and repository-relative.
- The configuration is not registered as a fourth Architecture, Policy, Tasks, or parallel document family.

#### Non-goals

- A central mutable inventory of every Project Koios repository.
- Cross-repository writes or ownership transfer.
- Store credentials, private paths, approvals, mutable progress, or release schedules.

### `define-forge-independent-operation-contracts` — Define forge-independent operation contracts

Define immutable inspect, check, plan, and apply request and result boundaries that remain local, deterministic, and independent of GitHub or another hosting forge.

- Value: `forge-independence`
- Estimated size: `large`
- Requirements bindings: `prototype-persistence-policy` (Deterministic identity and durability rules), `document-family-configuration` (Repository-relative configuration conventions), `continuity-and-authorization-policy` (Separation of planning, execution, and authorization)

#### Inputs

- Authoritative JSON-first versioning policy and generated Markdown.
- Reviewed open-source version-tool evaluation and adoption boundary.
- Owner-local version-surface configuration contract and representative configuration.

#### Outputs

- Forge-independent inspect, check, plan, and apply contract set.

#### Changes

- Define exact request, result, diagnostic, inspection-report, conformance-report, change-plan, and application-report records.
- Define deterministic serialization, source-hash binding, stale-state rejection, and all-or-nothing local application semantics.
- Define adapter boundaries for selected open-source tools without exposing their release actions.
- Define an optional future authorization integration boundary outside the four core operations.
- Exclude forge, pull-request, token, release, and publication concepts from the core records.

#### Acceptance

- Inspect, check, and plan contracts are non-mutating by construction.
- Apply consumes one exact plan and cannot select or revise target transitions.
- Every record is repository-relative, deterministic, and free of GitHub-specific types or URLs.
- External adapters cannot add commit, push, tag, publication, release, or approval behavior to the core operations.
- A future authorization provider can consume verified results without becoming a version-policy authority.

#### Non-goals

- Implement a GitHub App, credential broker, ruleset, or pull-request workflow.
- Define a release orchestration API.
- Make one hosting forge a required runtime dependency.

### `implement-version-management-tool` — Implement deterministic version-management tooling

Provide a repository-owned command with explicit inspect, check, plan, and apply operations for configured version surfaces under accepted policy.

- Value: `version-repeatability`
- Estimated size: `large`
- Requirements bindings: `package-metadata` (Representative managed package metadata), `public-project-record` (Representative managed public record), `schema-catalog` (Representative correlated schema records), `prototype-persistence-policy` (Required explicit handling after durability boundaries)

#### Inputs

- Authoritative JSON-first versioning policy and generated Markdown.
- Reviewed open-source version-tool evaluation and adoption boundary.
- Owner-local version-surface configuration contract and representative configuration.
- Forge-independent inspect, check, plan, and apply contract set.

#### Outputs

- Deterministic version-management command, owner-local configuration support, bounded open-source adapters, and documented operator interface.

#### Changes

- Implement the forge-independent operation contracts as a canonical standalone Python package and command against owner-local configuration.
- Integrate only the bounded open-source adapters accepted by the reviewed adoption boundary.
- Implement inspect and check as non-mutating operations.
- Implement plan as an exact non-mutating transition proposal.
- Implement apply as bounded local mutation of one unchanged reviewed plan.

#### Acceptance

- Inspect deterministically reports configured version surfaces without modifying files.
- Check deterministically reports policy and consistency violations without modifying files.
- Plan records exact paths, expected source hashes, old values, new values, and correlated updates without modifying files.
- Apply rejects dirty, stale, ambiguous, unsupported, or partially specified plans and changes only the reviewed repository-relative files.
- No operation commits, pushes, tags, opens pull requests, publishes packages, creates releases, or infers human approval.
- The canonical Python package and command run and remain testable without GitHub credentials, network access, Node, TypeScript, Pi, or another programming harness.

#### Non-goals

- A release orchestrator, deployment service, changelog generator, or dependency updater.
- Implement a TypeScript package or Pi-specific core before the Python implementation is reviewed and accepted.
- Automatic selection of major, minor, patch, compatibility, lifecycle, or migration decisions.
- Cross-repository writes from a single repository checkout without a separately accepted boundary.

### `inspect-version-surfaces` — Inspect configured version surfaces

Discover configured version identities and report their exact current values, owners, source bytes, durability classifications, and correlations without modifying repository files.

- Value: `version-inspection`
- Estimated size: `medium`
- Requirements bindings: `package-metadata` (Representative package field inspection), `public-project-record` (Representative public record inspection), `schema-catalog` (Representative schema and correlated evidence inspection), `prototype-persistence-policy` (Durability classification constraints)

#### Inputs

- Authoritative JSON-first versioning policy and generated Markdown.
- Owner-local version-surface configuration contract and representative configuration.
- Forge-independent inspect, check, plan, and apply contract set.

#### Outputs

- Deterministic version-surface inspection report.

#### Changes

- Read explicit repository-relative version configuration.
- Resolve each configured field against exact source bytes.
- Report semantic owner, version category, current value, durability state, and correlated fields.
- Return stable machine-readable and human-readable output without rewriting files.

#### Acceptance

- Identical repository bytes and arguments produce identical inspection output.
- Unknown, duplicated, unresolved, or unowned configured surfaces fail explicitly.
- Inspection reports Git evidence separately from semantic version values.
- Inspection performs no file, Git, network, or external-service mutation.

#### Non-goals

- Judge which version transition should occur.
- Validate a proposed transition or construct an update plan.
- Discover unconfigured version-like strings by heuristic scanning.

### `check-version-conformance` — Check version-policy conformance

Validate the inspected repository state against accepted version categories, ownership, durability, compatibility, and correlation rules without modifying repository files.

- Value: `version-conformance`
- Estimated size: `medium`
- Requirements bindings: `contract-governance` (Existing version and lifecycle distinctions), `prototype-persistence-policy` (Durability and migration validation rules), `schema-catalog` (Representative correlated version evidence)

#### Inputs

- Deterministic version-surface inspection report.
- Authoritative JSON-first versioning policy and generated Markdown.
- Forge-independent inspect, check, plan, and apply contract set.

#### Outputs

- Version-policy conformance report for configured version surfaces.

#### Changes

- Validate version syntax and category-specific rules.
- Validate owners, durability classifications, and correlated fields.
- Identify stale, ambiguous, inconsistent, unsupported, or unmanaged relationships.
- Return deterministic diagnostics suitable for local checks.

#### Acceptance

- Conforming state produces a deterministic success report.
- Every failure identifies the exact configured surface, violated rule, and source path.
- Equal numeric values do not establish shared compatibility or lifecycle.
- Check performs no file, Git, network, or external-service mutation.

#### Non-goals

- Select a target version or compatibility classification.
- Repair failed conformance automatically.
- Treat lifecycle, publication, or implementation status as version identity.

### `plan-version-change` — Plan an exact version change

Convert explicit human-selected target transitions into a deterministic non-mutating plan containing every required direct and correlated repository update.

- Value: `version-planning`
- Estimated size: `medium`
- Requirements bindings: `contract-governance` (Transition and compatibility constraints), `prototype-persistence-policy` (Durability-sensitive transition planning), `package-metadata` (Representative direct version field), `schema-catalog` (Representative correlated hash and byte evidence)

#### Inputs

- Deterministic version-surface inspection report.
- Version-policy conformance report for configured version surfaces.
- Authoritative JSON-first versioning policy and generated Markdown.
- Forge-independent inspect, check, plan, and apply contract set.
- Explicit human-selected version transitions.

#### Outputs

- Exact version-change plan with expected source hashes, old values, new values, correlated updates, and prohibited external actions.

#### Changes

- Validate explicit targets against accepted category-specific transition rules.
- Enumerate exact repository-relative fields and deterministic derived evidence that must change together.
- Record expected source hashes and old values for stale-state detection.
- Render stable human-readable and machine-readable plans without applying them.

#### Acceptance

- The plan contains no inferred major, minor, patch, compatibility, lifecycle, or migration decision.
- Every planned mutation names one exact source path, old value, new value, and reason.
- Incomplete correlated updates and unsupported transitions fail before a plan is emitted.
- Planning performs no file, Git, network, or external-service mutation.

#### Non-goals

- Apply the planned mutation.
- Choose target versions for the operator.
- Create commits, tags, releases, publications, pull requests, or migration approval.

### `apply-version-change` — Apply one reviewed version-change plan

Apply exactly one unchanged reviewed plan as bounded local repository mutations after revalidating source hashes, old values, policy, and worktree safety conditions.

- Value: `version-application`
- Estimated size: `medium`
- Requirements bindings: `prototype-persistence-policy` (Durability and migration safety boundary), `package-metadata` (Representative direct local mutation), `public-project-record` (Representative durable public record mutation), `schema-catalog` (Representative correlated evidence mutation)

#### Inputs

- Exact version-change plan with expected source hashes, old values, new values, correlated updates, and prohibited external actions.
- Authoritative JSON-first versioning policy and generated Markdown.
- Forge-independent inspect, check, plan, and apply contract set.
- Repository state matching the planned hashes and expected values.

#### Outputs

- Bounded local version changes and deterministic application report.

#### Changes

- Revalidate the complete plan and current repository state before mutation.
- Apply only the exact repository-relative changes enumerated by the plan.
- Reject partial application and preserve recoverable all-or-nothing local behavior.
- Report applied paths and post-apply values without performing external actions.

#### Acceptance

- Apply rejects dirty, stale, missing, ambiguous, unsupported, or modified plans before changing files.
- Successful application changes every planned local field and no unplanned field.
- Failure does not leave a partially applied version set.
- Apply does not commit, tag, push, publish, release, open pull requests, or claim approval.

#### Non-goals

- Select or revise the operator's target transitions.
- Run release, deployment, publication, or cross-repository orchestration.
- Treat local file mutation as compatibility, migration, review, or release acceptance.

### `verify-version-governance` — Verify version policy and core tool boundaries

Provide mapped tests and documentation proving deterministic policy, configuration, operation contracts, bounded local updates, and the absence of forge or release authority.

- Value: `version-assurance`
- Estimated size: `large`
- Requirements bindings: `document-family-configuration` (Policy rendering and validation commands), `policy-family-root` (Policy collection completeness), `prototype-persistence-policy` (Required durability and migration failure cases), `continuity-and-authorization-policy` (Separation of verification from authorization)

#### Inputs

- Authoritative JSON-first versioning policy and generated Markdown.
- Owner-local version-surface configuration contract and representative configuration.
- Forge-independent inspect, check, plan, and apply contract set.
- Deterministic version-management command, owner-local configuration support, bounded open-source adapters, and documented operator interface.

#### Outputs

- Mapped validation and test evidence for version-policy and tool conformance.

#### Changes

- Add policy rendering and collection tests.
- Add configuration and operation-contract validation tests.
- Add tool tests for inspection, conformance, planning, exact updates, stale-state rejection, and prohibited operations.
- Add fixtures covering independent and correlated version surfaces before and after durability boundaries.
- Document the operator boundary and recovery behavior for rejected or interrupted local updates.

#### Acceptance

- Tests distinguish validation, planning, local file mutation, compatibility decisions, authorization, and external release actions.
- Negative cases cover invalid versions, unsupported transitions, dirty state, stale expected values, missing correlated updates, unowned surfaces, and prohibited adapter behavior.
- Tests prove that inspect, check, and plan do not modify repository files.
- Tests prove that the core command requires no forge credentials or network access.
- Repository checks verify authoritative Policy JSON, generated Markdown, configuration, contracts, adapters, and core tool behavior together.

#### Non-goals

- Use a passing test as publication, compatibility, migration, authorization, or release approval.
- Exercise real package publication, Git pushes, tags, releases, pull requests, or remote repositories.
- Replace owner-repository integration evidence where a future cross-repository boundary is accepted.

### `integrate-github-app-authorization` — Integrate GitHub App authorization as the final boundary

After the forge-independent Python core is verified, integrate a restricted GitHub App identity and repository protections so approved automation clients, including an optional Pi adapter, may propose reviewed changes without acquiring human merge, tag, publication, or release authority.

- Value: `human-authorization`
- Estimated size: `large`
- Requirements bindings: `continuity-and-authorization-policy` (Explicit authorization required for commits, pushes, releases, and publication), `prototype-persistence-policy` (Durability and migration authority boundaries), `policy-family-root` (Project governance authority)

#### Inputs

- Mapped validation and test evidence for version-policy and tool conformance.
- Deterministic version-management command, owner-local configuration support, bounded open-source adapters, and documented operator interface.
- Forge-independent inspect, check, plan, and apply contract set.
- Separately reviewed GitHub identity, repository-permission, ruleset, and credential-broker requirements.

#### Outputs

- Reviewed GitHub App authorization integration and repository enforcement evidence.

#### Changes

- Create or select a dedicated GitHub App identity installed only on explicitly authorized repositories.
- Provide a minimal open-source credential broker that retains the App private key outside every programming harness and mints short-lived repository-scoped installation tokens.
- Expose the broker and authorization boundary through a harness-independent interface consumable by an optional Pi or future TypeScript adapter.
- Limit the automation identity to branch commits and pull-request proposal behavior without administration, workflow, package, deployment, tag, release, or ruleset-bypass permission.
- Configure CODEOWNERS and repository rulesets for human review, stale-approval dismissal, latest-push separation, protected branches, and protected release tags.
- Keep GitHub-specific requests and results outside the four core version-management operation contracts.

#### Acceptance

- The core version-management tool remains fully usable and testable without GitHub credentials, network access, Node, TypeScript, Pi, or another programming harness.
- The credential broker remains usable independently of Pi and does not require a TypeScript runtime.
- No programming harness receives the GitHub App private key or a human personal access token.
- Installation tokens are short-lived, repository-scoped, least-privilege, and unavailable for ruleset bypass or release-tag creation.
- An automation-authored version change cannot reach a protected branch without separately attributable human review under repository rules.
- Changes after approval invalidate or require renewed human review.
- Release tags, package publication, GitHub releases, and lifecycle promotion remain separately authorized human actions.

#### Non-goals

- Make the GitHub App a prerequisite for policy, configuration, contracts, core implementation, or local verification.
- Make Pi, Node, TypeScript, or another programming harness a required runtime dependency of the core or credential broker.
- Embed GitHub-specific types in the inspect, check, plan, or apply records.
- Give any programming harness a human GitHub identity, administration permission, bypass authority, release credentials, or long-lived unrestricted token.
- Implement other forge integrations before a separately reviewed need exists.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `establish-version-governance-and-tooling` | `inventory-version-surfaces` | Establishes the version identities, owners, consumers, and durability evidence that policy and tooling must address. |
| `establish-version-governance-and-tooling` | `define-versioning-policy` | Defines the authoritative rules for version meaning, transitions, compatibility, migration, and approval. |
| `establish-version-governance-and-tooling` | `evaluate-open-source-version-tools` | Establishes which open-source components may be used through bounded adapters and which authority-expanding tools are rejected. |
| `establish-version-governance-and-tooling` | `define-owner-local-version-configuration` | Defines how each owner repository declares its own managed version surfaces and correlated evidence. |
| `establish-version-governance-and-tooling` | `define-forge-independent-operation-contracts` | Defines non-mutating inspect, check, and plan contracts and bounded local apply semantics independently of any forge. |
| `establish-version-governance-and-tooling` | `implement-version-management-tool` | Implements deterministic inspection, conformance checking, planning, and bounded local updates under the policy. |
| `implement-version-management-tool` | `inspect-version-surfaces` | Provides deterministic non-mutating discovery and reporting for configured version surfaces. |
| `implement-version-management-tool` | `check-version-conformance` | Validates inspected version state against accepted policy without repairing or mutating it. |
| `implement-version-management-tool` | `plan-version-change` | Builds an exact non-mutating plan from explicit human-selected transitions. |
| `implement-version-management-tool` | `apply-version-change` | Applies one unchanged reviewed plan as bounded local repository mutations only. |
| `establish-version-governance-and-tooling` | `verify-version-governance` | Provides mapped evidence for policy rendering, tool behavior, negative cases, and authority boundaries. |
| `establish-version-governance-and-tooling` | `integrate-github-app-authorization` | Adds the separately reviewed final forge-specific authorization and repository-enforcement integration after the core is verified. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `inventory-version-surfaces` | Reviewed inventory of version identities, authorities, consumers, durability boundaries, and current update mechanisms. | `define-versioning-policy` | Reviewed inventory of version identities, authorities, consumers, durability boundaries, and current update mechanisms. | Policy categories and transition rules require a reviewed inventory of distinct maintained version identities. |
| `inventory-version-surfaces` | Reviewed inventory of version identities, authorities, consumers, durability boundaries, and current update mechanisms. | `evaluate-open-source-version-tools` | Reviewed inventory of version identities, authorities, consumers, durability boundaries, and current update mechanisms. | Tool evaluation must address the actual reviewed version surfaces and ownership boundaries. |
| `define-versioning-policy` | Authoritative JSON-first versioning policy and generated Markdown. | `implement-version-management-tool` | Authoritative JSON-first versioning policy and generated Markdown. | Tool transition validation and correlated updates must implement accepted policy rather than invent version semantics. |
| `inventory-version-surfaces` | Reviewed inventory of version identities, authorities, consumers, durability boundaries, and current update mechanisms. | `define-owner-local-version-configuration` | Reviewed inventory of version identities, authorities, consumers, durability boundaries, and current update mechanisms. | Owner-local configuration must describe only reviewed version identities and ownership boundaries. |
| `define-versioning-policy` | Authoritative JSON-first versioning policy and generated Markdown. | `inspect-version-surfaces` | Authoritative JSON-first versioning policy and generated Markdown. | Inspection categories and durability labels must use accepted policy vocabulary. |
| `inspect-version-surfaces` | Deterministic version-surface inspection report. | `check-version-conformance` | Deterministic version-surface inspection report. | Conformance checking evaluates the exact configured state reported by inspection. |
| `define-versioning-policy` | Authoritative JSON-first versioning policy and generated Markdown. | `check-version-conformance` | Authoritative JSON-first versioning policy and generated Markdown. | Conformance checks require accepted category, ownership, durability, and compatibility rules. |
| `inspect-version-surfaces` | Deterministic version-surface inspection report. | `plan-version-change` | Deterministic version-surface inspection report. | Planning records exact current paths, values, and source hashes from inspection. |
| `check-version-conformance` | Version-policy conformance report for configured version surfaces. | `plan-version-change` | Version-policy conformance report for configured version surfaces. | Planning begins only from a state whose relevant policy violations are explicitly reported. |
| `define-versioning-policy` | Authoritative JSON-first versioning policy and generated Markdown. | `plan-version-change` | Authoritative JSON-first versioning policy and generated Markdown. | Planned transitions and correlated updates must satisfy accepted policy. |
| `plan-version-change` | Exact version-change plan with expected source hashes, old values, new values, correlated updates, and prohibited external actions. | `apply-version-change` | Exact version-change plan with expected source hashes, old values, new values, correlated updates, and prohibited external actions. | Apply may mutate local files only from one complete reviewed plan. |
| `define-versioning-policy` | Authoritative JSON-first versioning policy and generated Markdown. | `apply-version-change` | Authoritative JSON-first versioning policy and generated Markdown. | Apply revalidates the plan and current state against accepted policy before mutation. |
| `define-versioning-policy` | Authoritative JSON-first versioning policy and generated Markdown. | `verify-version-governance` | Authoritative JSON-first versioning policy and generated Markdown. | Policy rendering, collection, and semantic rules require direct mapped verification. |
| `implement-version-management-tool` | Deterministic version-management command, owner-local configuration support, bounded open-source adapters, and documented operator interface. | `verify-version-governance` | Deterministic version-management command, owner-local configuration support, bounded open-source adapters, and documented operator interface. | Tool conformance and authority boundaries require executable evidence against the implemented command. |
| `define-versioning-policy` | Authoritative JSON-first versioning policy and generated Markdown. | `evaluate-open-source-version-tools` | Authoritative JSON-first versioning policy and generated Markdown. | Open-source tools must be evaluated against accepted version meaning, transition, compatibility, and authority rules. |
| `define-versioning-policy` | Authoritative JSON-first versioning policy and generated Markdown. | `define-owner-local-version-configuration` | Authoritative JSON-first versioning policy and generated Markdown. | Owner-local configuration fields and invariants must implement accepted policy vocabulary and ownership rules. |
| `evaluate-open-source-version-tools` | Reviewed open-source version-tool evaluation and adoption boundary. | `define-owner-local-version-configuration` | Reviewed open-source version-tool evaluation and adoption boundary. | Configuration design must account for the exact bounded adapters and rejected authority-expanding behavior. |
| `define-versioning-policy` | Authoritative JSON-first versioning policy and generated Markdown. | `define-forge-independent-operation-contracts` | Authoritative JSON-first versioning policy and generated Markdown. | Operation contracts must implement accepted transition, durability, compatibility, and authority rules. |
| `evaluate-open-source-version-tools` | Reviewed open-source version-tool evaluation and adoption boundary. | `define-forge-independent-operation-contracts` | Reviewed open-source version-tool evaluation and adoption boundary. | Operation contracts must bound the behavior of each adopted open-source component. |
| `define-owner-local-version-configuration` | Owner-local version-surface configuration contract and representative configuration. | `define-forge-independent-operation-contracts` | Owner-local version-surface configuration contract and representative configuration. | Inspect, check, plan, and apply contracts operate only on explicit owner-local configuration. |
| `evaluate-open-source-version-tools` | Reviewed open-source version-tool evaluation and adoption boundary. | `implement-version-management-tool` | Reviewed open-source version-tool evaluation and adoption boundary. | Implementation may use only the reviewed bounded adapters and adoption boundary. |
| `define-owner-local-version-configuration` | Owner-local version-surface configuration contract and representative configuration. | `implement-version-management-tool` | Owner-local version-surface configuration contract and representative configuration. | The implementation consumes repository-owned configuration rather than a central mutable inventory. |
| `define-forge-independent-operation-contracts` | Forge-independent inspect, check, plan, and apply contract set. | `implement-version-management-tool` | Forge-independent inspect, check, plan, and apply contract set. | The core command implements the accepted forge-independent operation contracts. |
| `define-owner-local-version-configuration` | Owner-local version-surface configuration contract and representative configuration. | `inspect-version-surfaces` | Owner-local version-surface configuration contract and representative configuration. | Inspection discovers only surfaces declared by the invoked repository. |
| `define-forge-independent-operation-contracts` | Forge-independent inspect, check, plan, and apply contract set. | `inspect-version-surfaces` | Forge-independent inspect, check, plan, and apply contract set. | Inspection behavior and output must satisfy the accepted non-mutating contract. |
| `define-forge-independent-operation-contracts` | Forge-independent inspect, check, plan, and apply contract set. | `check-version-conformance` | Forge-independent inspect, check, plan, and apply contract set. | Conformance checking must remain non-mutating and follow the accepted contract. |
| `define-forge-independent-operation-contracts` | Forge-independent inspect, check, plan, and apply contract set. | `plan-version-change` | Forge-independent inspect, check, plan, and apply contract set. | Planning must be deterministic, non-mutating, and based on explicit human-selected targets. |
| `define-forge-independent-operation-contracts` | Forge-independent inspect, check, plan, and apply contract set. | `apply-version-change` | Forge-independent inspect, check, plan, and apply contract set. | Apply must consume one exact reviewed plan and remain limited to local repository mutations. |
| `define-owner-local-version-configuration` | Owner-local version-surface configuration contract and representative configuration. | `verify-version-governance` | Owner-local version-surface configuration contract and representative configuration. | Verification must cover valid, invalid, ambiguous, stale, and unsupported owner-local configurations. |
| `define-forge-independent-operation-contracts` | Forge-independent inspect, check, plan, and apply contract set. | `verify-version-governance` | Forge-independent inspect, check, plan, and apply contract set. | Verification must prove each operation's mutation and authority boundary. |
| `verify-version-governance` | Mapped validation and test evidence for version-policy and tool conformance. | `integrate-github-app-authorization` | Mapped validation and test evidence for version-policy and tool conformance. | Forge-specific authorization integration begins only after the forge-independent core is verified. |
| `implement-version-management-tool` | Deterministic version-management command, owner-local configuration support, bounded open-source adapters, and documented operator interface. | `integrate-github-app-authorization` | Deterministic version-management command, owner-local configuration support, bounded open-source adapters, and documented operator interface. | The final integration binds restricted credentials to an already reviewed local tool boundary. |
| `define-forge-independent-operation-contracts` | Forge-independent inspect, check, plan, and apply contract set. | `integrate-github-app-authorization` | Forge-independent inspect, check, plan, and apply contract set. | GitHub integration must preserve the core operation contracts and may not expand their authority. |
