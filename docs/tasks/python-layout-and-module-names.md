<!-- Generated from specs/json/tasks/python-layout-and-module-names.json. -->

# Align Python roots and semantic module names

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/python-layout-and-module-names.json`](../../specs/json/tasks/python-layout-and-module-names.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/python-layout-and-module-names.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.python-layout-and-module-names`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9fbb573a8ae55044cc8dcdab3e93a9d89ac1774bd5560885d80f309bf41fe989`

## Purpose

Move the complete Python package and Python-owned tests into explicit python/src and python/test roots while replacing ambiguous schema and test-validator module names before downstream adoption.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.python-layout-and-module-names#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `architecture-topology` | docs/architecture/README.md | `e229f0ca9ae1334c06b33ab098c1c823fa0a526c0493bbc126bc35f9670680e2` | 4316 |
| `python-code-policy` | specs/json/policy/python/code.json | `e30698a44dac1593cff843e2fcd56657f23f9a815a8453a27f15293d1f792e84` | 99087 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `99723e838be45de62cffd243c239699322fa3ecafd73c67cf3e1d13f4d2cc96b` | 28065 |
| `projectkoios-architecture` | specs/json/architecture/projectkoios/index.json | `5ae519a94590dd56624b5a45ddcf7458159d22e40e6a032a1a7adbcc6730c12e` | 11051 |

## Tasks

### `align-python-layout-and-module-names` — Align Python layout and semantic module names

Establish one coherent language-owned Python source and test topology with precise importable module names.

- Value: `semantic-layout-clarity`
- Estimated size: `large`
- Requirements bindings: `architecture-topology` (Architecture source-mirroring topology), `python-code-policy` (Module, package, and Actionizer naming rules), `python-testing-policy` (Python test ownership and path rules), `projectkoios-architecture` (Current package boundaries and mappings)

#### Inputs

- Current Python package, tests, build configuration, architecture mappings, and downstream schema API.

#### Outputs

- A reviewed atomic Python layout and module-name migration with current generated evidence.

#### Changes

- Move Python source and Python-owned tests atomically.
- Rename ambiguous schema and validation modules before wider adoption.
- Update configuration, documentation, task evidence, and downstream migration guidance.

#### Acceptance

- The installed package resolves only from python/src.
- Pytest resolves Python tests only from python/test.
- No public module uses a Python keyword or semantically reversed package path.
- All maintained validation and drift checks pass.

#### Non-goals

- Move TypeScript source or tests.
- Change domain behavior or Task wire compatibility.
- Create another Python distribution.

### `move-python-source-and-tests` — Move Python source and tests atomically

Relocate the complete Python package to python/src and Python-owned tests to python/test without splitting package authority.

- Value: `language-owned-python-roots`
- Estimated size: `large`
- Requirements bindings: `architecture-topology` (Source-mirroring and current-document rule), `python-testing-policy` (Mirrored package test ownership and fixtures)

#### Inputs

- Current Python source, Python tests, fixtures, configuration, and path references.

#### Outputs

- One coherent python/src package root and python/test evidence root.

#### Changes

- Move the complete projectkoios package into python/src/projectkoios.
- Move Python test packages, fixtures, and conformance tests beneath python/test while retaining TypeScript tests in their existing owner root.
- Update build, pytest, MyPy, tools, architecture mappings, and repository-relative fixture paths.

#### Acceptance

- Wheel and editable discovery use python/src.
- Pytest discovery uses python/test.
- TypeScript paths and package behavior remain unchanged.
- No stale python/src or Python tests path remains in maintained authority.

#### Non-goals

- Move TypeScript source or tests within this Python-only migration task; a separately owned follow-up may relocate them.
- Rename unrelated domain packages.
- Change generated schema identities.

### `rename-schema-and-validation-modules` — Rename schema and validation modules semantically

Replace broad or syntactically awkward module names with precise JSON Schema and Python test filename ownership names.

- Value: `semantic-module-identity`
- Estimated size: `medium`
- Requirements bindings: `python-code-policy` (Meaningful noun-based Actionizer and package ownership rules), `projectkoios-architecture` (Current schema and validation boundaries to migrate)

#### Inputs

- One coherent python/src package root and python/test evidence root.

#### Outputs

- Precise projectkoios.json_schema and projectkoios.validation public APIs with migrated consumers.

#### Changes

- Rename projectkoios.json_schema to projectkoios.json_schema.
- Replace projectkoios.validation.class with projectkoios.validation.python_test_file_names.
- Rename the filename validation Actionizer and paired request and result to noun-based validation names.
- Update imports, tests, architecture, commands, and downstream migration guidance without compatibility aliases.

#### Acceptance

- Every public module is importable through ordinary Python syntax.
- Module paths state the owned domain rather than implementation history or reversed relationships.
- The generated JSON Schema API and filename validator retain verified behavior.

#### Non-goals

- Retain aliases for unreleased branch-only import paths.
- Create a general validator registry.
- Broaden JSON Schema generation beyond the reviewed annotation contract.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `align-python-layout-and-module-names` | `move-python-source-and-tests` | Provides the atomic language-owned filesystem and configuration topology. |
| `align-python-layout-and-module-names` | `rename-schema-and-validation-modules` | Provides precise importable module and Actionizer identities within the new root. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `move-python-source-and-tests` | One coherent python/src package root and python/test evidence root. | `rename-schema-and-validation-modules` | One coherent python/src package root and python/test evidence root. | Module renames are applied once within the final language-owned source and test roots. |
