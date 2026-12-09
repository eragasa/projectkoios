<!-- Generated from specs/json/tasks/document-family.json. -->

# Establish the Tasks document family

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/document-family.json`](../../specs/json/tasks/document-family.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/document-family.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.document-family`
- Document version: `0.1.0`
- Status: **Accepted**
- Source SHA-256: `c0019fbfcc8629364e8279c3316876704537c95d290a4c1fa5499ff03a15b57b`

## Purpose

Define and verify a genuine JSON-authoritative Tasks family for human-reviewable, non-executable development-task records without manufacturing execution order.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.document-family#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `python-code-policy` | specs/json/policy/python/code.json | `e30698a44dac1593cff843e2fcd56657f23f9a815a8453a27f15293d1f792e84` | 99087 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `99723e838be45de62cffd243c239699322fa3ecafd73c67cf3e1d13f4d2cc96b` | 28065 |
| `projectkoios-architecture` | specs/json/architecture/projectkoios/index.json | `5ae519a94590dd56624b5a45ddcf7458159d22e40e6a032a1a7adbcc6730c12e` | 11051 |
| `document-family-configuration` | specs/json/document-families/configuration.json | `799bf91d28e1cefdab87797e8543047829f43655127b1d64a0181313b3dc7497` | 863 |
| `task-document-contract` | specs/json/tasks/schema/v0/schema.json | `395241e4dcf85f8d8fe1329d38046dddc8c1710991832f1a2f39652e1bf3c2a8` | 6891 |

## Tasks

### `establish-tasks-document-family` — Establish the Tasks document family

Provide one coherent configured family for authoritative development-task JSON, semantic validation, deterministic Markdown, architecture, and mapped evidence.

- Value: `continuity`
- Estimated size: `large`
- Requirements bindings: `python-code-policy` (Python object and helper ownership rules), `python-testing-policy` (Test organization and verification rules), `projectkoios-architecture` (Product architecture ownership), `document-family-configuration` (Configured family ownership), `task-document-contract` (Task structure and graph invariants)

#### Inputs

- Authoritative Python code, testing, and product architecture sources.
- Configured document-family roots and commands.
- The authoritative task-document contract.

#### Outputs

- A genuine Tasks family with current generated documentation and validation evidence.

#### Changes

- Replace the policy-shaped Tasks alias with a task-specific document type.
- Implement the complete task-document vertical slice.
- Keep task records declarative and non-executable.

#### Acceptance

- The Tasks renderer validates and renders every authoritative task source.
- The complete repository verification suite passes.
- No task or graph relationship grants execution authority.

#### Non-goals

- A workflow engine, scheduler, task database, or authorization service.
- Automatic inference of identifiers, decomposition, or dependencies.

### `define-task-contract` — Define the task-document contract

Make task identities, source evidence, decomposition, and direct prerequisites strict and human-reviewable.

- Value: `reviewability`
- Estimated size: `medium`
- Requirements bindings: `projectkoios-architecture` (Architecture constraints), `document-family-configuration` (Family source and output roots)

#### Inputs

- Authoritative product architecture constraints.
- Configured document-family roots and commands.

#### Outputs

- An authoritative Tasks JSON Schema with readable identifiers and typed graph relationships.

#### Changes

- Place the canonical schema under the Tasks source tree.
- Separate decomposition from direct output-to-input dependencies.
- Require one composite root and meaningful child decomposition.

#### Acceptance

- The schema accepts valid decomposed task documents.
- The schema rejects unknown fields and opaque generic counter identifiers.

#### Non-goals

- Generating identifiers or graph edges for authors.
- Encoding execution order in task IDs or array positions.

### `implement-task-semantics` — Implement task semantics and validation

Reconstruct immutable task records and reject invalid identities, evidence, references, and graph structure.

- Value: `integrity`
- Estimated size: `large`
- Requirements bindings: `task-document-contract` (Structural contract), `python-code-policy` (DataObject and helper ownership rules)

#### Inputs

- The authoritative task-document contract.
- Authoritative Python object and helper ownership rules.

#### Outputs

- Immutable task records and a configured validator with correlated invariants.

#### Changes

- Add task source, task node, edge, document, and validator classes.
- Verify requirements-source hashes and byte counts.
- Reject unresolved endpoints, duplicate identities, self-edges, unary decomposition, unreachable tasks, and graph cycles.

#### Acceptance

- Semantic reconstruction round-trips canonical JSON.
- Invalid graph and source evidence fails through public validators.

#### Non-goals

- Judging task value or semantic clarity without human review.
- Inferring omitted tasks or relationships from prose.

### `render-task-documents` — Render task documents deterministically

Produce readable Markdown without deriving unstated task identity, order, or graph facts.

- Value: `usability`
- Estimated size: `medium`
- Requirements bindings: `task-document-contract` (Rendered task fields), `document-family-configuration` (Derived rendering context)

#### Inputs

- The authoritative task-document contract.
- Configured document-family roots and commands.

#### Outputs

- A task-specific renderer and unified CLI dispatch.

#### Changes

- Render provenance, source evidence, task fields, decomposition, and dependencies.
- State explicitly when no dependencies are asserted.
- Keep generated output byte-current through the unified command.

#### Acceptance

- Rendered Markdown identifies its authoritative source and exact source hash.
- Task array order is never described as execution order.
- The Tasks family no longer uses Policy validators or renderers.

#### Non-goals

- Reconstructing JSON from Markdown.
- Scheduling, dispatching, or executing task nodes.

### `document-and-verify-task-family` — Document and verify the task family

Bind the implementation to current architecture pages, schema catalog evidence, generated outputs, and focused tests.

- Value: `maintainability`
- Estimated size: `medium`
- Requirements bindings: `projectkoios-architecture` (Architecture ownership and vertical-slice rules), `python-testing-policy` (Verification and test organization rules), `task-document-contract` (Schema and semantic evidence)

#### Inputs

- Authoritative product architecture and Python testing rules.
- The authoritative task-document contract.

#### Outputs

- Current architecture documentation and mapped verification evidence.

#### Changes

- Add authoritative architecture JSON for task document classes.
- Register the canonical task schema and exact bytes.
- Add class-owned schema, semantic, validator, renderer, and configuration tests.

#### Acceptance

- Architecture topology and all configured render checks pass.
- Ruff, Mypy, Pytest, and diff checks pass.

#### Non-goals

- Release publication, committing, or pushing.
- Migrating unrelated architecture subtrees.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `establish-tasks-document-family` | `define-task-contract` | Defines the authoritative structure and identity rules used by the family. |
| `establish-tasks-document-family` | `implement-task-semantics` | Enforces the document's correlated identity, evidence, and graph invariants. |
| `establish-tasks-document-family` | `render-task-documents` | Provides deterministic human-readable output without adding graph authority. |
| `establish-tasks-document-family` | `document-and-verify-task-family` | Binds the implementation to architecture and executable verification evidence. |

## Dependencies

No prerequisite dependencies are asserted. Task and array order does not imply execution order.
