<!-- Generated from specs/json/tasks/field-constraint-contract.json. -->

# Unify dataclass field constraints across runtime and JSON Schema

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/field-constraint-contract.json`](../../specs/json/tasks/field-constraint-contract.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/field-constraint-contract.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.field-constraint-contract`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `3778ccf4c1d6b907b72b5e7d61032449dcc71b489a3704d61f0f566e70c8598d`

## Purpose

Establish one closed Mothership-owned dataclass field-constraint contract that is parsed once and consumed consistently by model-first Draft 2020-12 JSON Schema generation and BaseTypedRecord runtime validation, while preserving current generated artifacts and avoiding a generic runtime JSON Schema engine.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.field-constraint-contract#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `base-typed-record-architecture` | specs/json/architecture/projectkoios/serialization/records/BaseTypedRecord/index.json | `495b5a8c573c3f99d6af69bd358d0ed67794f34bf495d426d6906d51ebc6e473` | 4458 |
| `dataobject-schema-architecture` | specs/json/architecture/projectkoios/json_schema/data_object/index.json | `b11e3b74c39edb1a1a7a214481de10f018e978fb58498fb49b1fe539678b61f6` | 2634 |
| `base-typed-record-source` | python/src/projectkoios/serialization/records.py | `65a058689db82358d0a16a311db8221db8773d20a155d2a7d6587da24859f874` | 13722 |
| `dataobject-schema-source` | python/src/projectkoios/json_schema/data_object.py | `0580991ebdbdfd1112c2f03dfc3d4f783d9c839ee34c3f8aa9720802f01bf4c1` | 17828 |
| `python-code-policy` | specs/json/policy/python/code.json | `e30698a44dac1593cff843e2fcd56657f23f9a815a8453a27f15293d1f792e84` | 99087 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `99723e838be45de62cffd243c239699322fa3ecafd73c67cf3e1d13f4d2cc96b` | 28065 |
| `model-first-schema-task` | specs/json/tasks/dataobject-schema-generation.json | `4966af42e3ca637ba7069d64454c989cd3ec0358f957db5e26e7d192315d701f` | 10145 |

## Tasks

### `establish-field-constraint-contract` — Establish the shared field-constraint contract

Replace independent metadata interpretation with one bounded, typed, fail-closed constraint contract shared by schema generation and typed-record runtime validation.

- Value: `single-field-constraint-authority`
- Estimated size: `medium`
- Requirements bindings: `base-typed-record-architecture` (Current cooperative runtime structural-validation boundary), `dataobject-schema-architecture` (Current model-first schema metadata contract), `python-code-policy` (Ownership, dependency, typing, and failure-boundary rules), `python-testing-policy` (Independent-oracle and compatibility evidence requirements), `model-first-schema-task` (Existing generated-artifact and Task compatibility commitments)

#### Inputs

- Current BaseTypedRecord structural-validation seam, model-first JSON Schema generator, in-repository field metadata, and Python code and testing policies.

#### Outputs

- A reviewed shared constraint representation, deterministic migration of current metadata, integrated schema/runtime consumers, and conformance evidence.

#### Changes

- Inventory every in-repository json_schema and json_schema_items shape and define the exact supported semantic subset.
- Introduce one neutral Mothership-owned parser and immutable constraint representation consumed by both serialization and JSON Schema code without a dependency cycle.
- Migrate current metadata deterministically and preserve generated schema bytes unless an explicitly versioned correction is required.
- Apply supported constraints after BaseTypedRecord structural annotation validation while retaining concrete-owner responsibility for correlated domain invariants.

#### Acceptance

- Constraint metadata has one source interpretation and unsupported keys, values, applicability combinations, and recursive schemas fail closed.
- BaseTypedRecord and DataObjectSchemaGenerator consume the same parsed constraint representation rather than duplicating keyword logic.
- Current generated Task schema bytes and Task document-family compatibility remain unchanged, or any necessary difference is separately versioned and migration-tested.
- Runtime and generated-schema decisions agree for representative accepted and rejected values under an independent Draft 2020-12 oracle.

#### Non-goals

- Implement a general-purpose JSON Schema evaluator in BaseTypedRecord.
- Interpret arbitrary third-party JSON Schema keywords, formats, references, conditionals, or unevaluated-property behavior.
- Move correlated domain invariants, derived-state checks, persistence, or Workflow route behavior into the shared constraint layer.
- Change Workflow, Bootstrap, or References ownership boundaries in this task.

### `define-closed-constraint-semantics` — Define the closed constraint semantics

Specify the exact field and homogeneous-item constraints that can be represented, rendered to Draft 2020-12, and evaluated against typed runtime values without semantic drift.

- Value: `closed-constraint-semantics`
- Estimated size: `medium`
- Requirements bindings: `dataobject-schema-source` (Current metadata extraction and safe JSON-value handling), `base-typed-record-source` (Current closed annotation validator sieve), `python-code-policy` (Closed typed implementation constraints)

#### Inputs

- Complete inventory of current json_schema and json_schema_items metadata plus current generated artifacts.

#### Outputs

- A typed constraint representation, applicability matrix, regex portability rule, equality rule, and deterministic legacy-metadata migration.

#### Changes

- Cover the currently used length, collection-bound, uniqueness, enumeration, pattern, and bounded logical-exclusion forms through explicit typed variants.
- Define exact numeric and string boundary types, JSON-compatible enumeration values, homogeneous item application, and fail-closed error messages.
- Define a portable pattern subset and conformance fixtures so runtime matching and Draft 2020-12 validation agree for supported expressions.
- Reject structural schema overrides and metadata outside the reviewed subset before either consumer emits or evaluates constraints.

#### Acceptance

- Every currently used in-repository metadata shape has one reviewed deterministic representation or an explicit versioned migration disposition.
- Constraint applicability is determined from the resolved field annotation and cannot silently target an incompatible scalar or container.
- Recursive aliases, arbitrary nested schemas, references, and unsupported regex constructs fail closed with stable field-owned diagnostics.
- The shared contract introduces no Any, cast, hook registry, metaclass, Pydantic, Ajv, or network resolution.

#### Non-goals

- Support the complete Draft 2020-12 vocabulary.
- Guarantee equivalence for regex syntax outside the declared portable subset.
- Infer constraints from concrete-owner post-init code.

### `integrate-and-verify-field-constraints` — Integrate and verify shared field constraints

Use the shared constraint contract in both consumers and prove runtime/schema agreement without regressing existing artifacts or downstream typed records.

- Value: `runtime-schema-conformance`
- Estimated size: `medium`
- Requirements bindings: `python-testing-policy` (Independent oracle, regression, and evidence-claim boundaries), `model-first-schema-task` (Generated artifact and downstream compatibility baseline), `base-typed-record-architecture` (Concrete-owner invariant boundary)

#### Inputs

- Reviewed typed constraint representation, applicability rules, and deterministic metadata migration.

#### Outputs

- Integrated runtime and schema consumers, focused independent-oracle tests, current generated artifacts, architecture updates, and downstream migration guidance.

#### Changes

- Render the typed constraint representation into deterministic Draft 2020-12 field and homogeneous-item schema fragments.
- Compile the same representation into runtime validators executed by BaseTypedRecord after annotation validation.
- Add cross-consumer fixtures that compare runtime admission with Draft202012Validator decisions for the supported subset.
- Revalidate Mothership schemas and the exact Workflow integration artifact without moving Workflow-owned invariants into Mothership.

#### Acceptance

- Representative values receive identical accept/reject decisions from BaseTypedRecord and the independently evaluated generated schema.
- Exact built-in type rules remain intact, including rejection of bool where integer or number is required.
- Current Mothership tests, schema drift checks, render checks, type checks, lint, packaging, and architecture topology pass.
- The pinned Workflow integration remains installable and its full SDK/service validation passes against the resulting exact Mothership revision.

#### Non-goals

- Publish packages, merge branches, or deploy services.
- Require BaseTypedRecord subclasses to repeat ordinary field constraints in owner post-init methods.
- Use passing generated-schema tests as evidence for unrelated domain correlations.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `establish-field-constraint-contract` | `define-closed-constraint-semantics` | Defines the single typed constraint vocabulary and deterministic migration required by both consumers. |
| `establish-field-constraint-contract` | `integrate-and-verify-field-constraints` | Applies the reviewed contract to schema and runtime consumers and supplies conformance evidence. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `define-closed-constraint-semantics` | A typed constraint representation, applicability matrix, regex portability rule, equality rule, and deterministic legacy-metadata migration. | `integrate-and-verify-field-constraints` | Reviewed typed constraint representation, applicability rules, and deterministic metadata migration. | Runtime and schema consumers cannot share semantics until the exact bounded vocabulary and migration are reviewed. |
