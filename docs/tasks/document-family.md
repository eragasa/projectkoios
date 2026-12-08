<!-- Generated from specs/json/tasks/document-family.json. -->

# Establish the Tasks document family

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/document-family.json`](../../specs/json/tasks/document-family.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/document-family.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.document-family`
- Document version: `0.1.0`
- Status: **Accepted**
- Source SHA-256: `3d718575fb330ed81de5863291832e4ada632af9beb784096fd3929286d250b2`

## Purpose

Define and verify a genuine JSON-authoritative Tasks family for human-reviewable, non-executable development-task records without manufacturing execution order.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.document-family#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `python-code-policy` | specs/json/policy/python/code.json | `1bc5ea7ea1196240b7734d37d1e99261d349ecf073592b6dbcc23cffc1158780` | 99087 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `f88b31f7bc32a01f58621137b78b1127008cd469d3c9470d1ed8946af2e429ed` | 28059 |
| `projectkoios-architecture` | specs/json/architecture/projectkoios/index.json | `a07514610a32bee6ab49258ebb9d1e4fe791637912e508945f5a889ecb061719` | 10931 |
| `document-family-configuration` | specs/json/document-families/configuration.json | `a1d5e266dacd267ff26cb641635c32cf2c6f30f9399bd6fd54d317b5e2454055` | 796 |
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
