<!-- Generated from specs/json/architecture/projectkoios/tasks/conformance/index.json. -->

# Task-family fixture and conformance audit

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/conformance/index.json`](../../../../../specs/json/architecture/projectkoios/tasks/conformance/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/conformance/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.conformance`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `c6839f0794764ef110c637ab02a573f74236655ebc377dcc646a447a5d16f0fa`

## Scope and authority

This record audits the currently enforced Task-family contract at mothership revision `6cc82776d32d3d680ff30fa47265743fe5c1d198`. It maps Python-owned Task, DevelopmentTask, ArchitectureTask, and ImplementationTask behavior; shared DevelopmentTask document records; graph relations; configured validation; deterministic rendering; and the versioned Python/TypeScript compatibility baseline to maintained tests, fixtures, and exact expected outcomes.

The audit is bounded to fixture and conformance parity. It adds no Workflow, SNAKES, runtime iteration, migration, release, publication, Bootstrap, package-provider, or independent TypeScript specialization semantics. Authoritative Tasks JSON and schema bytes remain unchanged.

## Fixture reuse decision

No new fixture file is justified. `valid-rooted-decomposition.json`, `valid-direct-dependency.json`, `source-evidence/valid.json`, `invalid-identifiers.json`, and `duplicate-member.json` already provide the smallest language-neutral valid, identifier-negative, strict-JSON-negative, graph, mapping, source-evidence, and canonical-byte inputs. Demonstrated gaps were missing assertions against those maintained fixtures or compact Python-only record values, not missing canonical input documents.

- The rooted-decomposition fixture remains the shared positive oracle for exact record mappings, source order, rooted contribution graphs, and an empty dependency graph.
- The direct-dependency fixture remains the shared positive oracle for exact output-to-input relations and cross-language canonical JSON bytes.
- The source-evidence fixture remains the shared positive oracle for repository-relative exact bytes, byte count, and SHA-256 evidence.
- The identifier and duplicate-member fixtures remain shared negative oracles; invalid semantic graph partitions are derived by one bounded mutation of an existing valid fixture in each owning test.
- Generic Task and Python specialization cases remain direct immutable values because adding them to the DevelopmentTask wire fixtures would violate the compatibility boundary.

## Python-owned Task-family invariant map

| Enforced invariant | Maintained evidence and independent oracle | Audit result |
| --- | --- | --- |
| Task identity is a lowercase semantic local slug and rejects generic counters, UUIDs, hashes, and invalid syntax. | `test__Task.py::test__task__requires_semantic_identifier`; `invalid-identifiers.json`; Python and TypeScript document identifier-negative tests; schema `local_identifier`. | Covered by the shared identifier validator and independent schema vectors; no new fixture required. |
| Task title and objective are exact nonempty strings; inputs, outputs, acceptance, and non-goals are exact ordered string inventories with nonempty values and no duplicates. | Existing exact mapping round trip plus `test__task_family_conformance.py::test__Task__rejects_intrinsic_invalid_partitions` for empty scalar text, wrong list shape, empty statement, and duplicate statement. | Demonstrated negative-case gap closed by Python tests. |
| Task non_goals is nonempty. | `test__task_family_conformance.py::test__Task__rejects_intrinsic_invalid_partitions[empty-non-goals]` with exact `ValueError` diagnostic. | Demonstrated negative-case gap closed by Python test. |
| Task mapping fields are exact, source provenance is excluded, mapping order is deterministic, and instances are frozen and slotted. | `test__Task.py` exact mapping, undeclared source binding, immutability, and DevelopmentTask specialization tests. | Existing evidence reused. |
| DevelopmentTask inherits every generic invariant and adds unique changes, optional semantic value, a closed optional estimate, and a nonempty unique TaskSourceBinding inventory. | Existing inheritance and compatibility mapping tests; `test__task_family_conformance.py::test__DevelopmentTask__rejects_intrinsic_invalid_partitions`; TypeScript duplicate-binding test. | Demonstrated Python negative-case gaps closed; shared wire behavior remains unchanged. |
| ArchitectureTask and ImplementationTask are frozen zero-additional-field DevelopmentTask specializations with no discriminator or extra mapping field. | `test__TaskSpecializations.py` field inventory, exact mapping, inherited validation, and immutability; `test__task_family_conformance.py::test__specialization_mapping__rejects_unsupported_shape`. | Unsupported-shape gap closed without adding TypeScript classes or wire semantics. |

## Shared record and mapping invariant map

| Enforced invariant | Maintained evidence and independent oracle | Audit result |
| --- | --- | --- |
| TaskSourceMaterial has an exact semantic source ID, requirements_source role, nonempty repository path, lowercase SHA-256, and nonnegative JavaScript-safe byte count. | Tasks schema; Python and TypeScript safe-integer tests; shared source-evidence validator tests; new Python and TypeScript invalid role, digest or count record assertions. | Intrinsic negative partitions and cross-language safe-integer behavior are covered. |
| TaskSourceBinding has exact source_id and nonempty source_label fields. | Shared fixture round trips in Python and TypeScript; new Python and TypeScript empty-label assertions; unresolved-reference document tests. | Record and correlated-reference behavior are covered. |
| DevelopmentTask, source, binding, decomposition, and dependency mappings retain exact snake_case keys and source order. | Python compatibility exact mapping; TypeScript `task_records.test.ts` shared-fixture round trips; canonical document JSON fingerprints in both languages. | Existing independent mapping and byte oracles reused. |
| Decomposition and dependency edge records use semantic endpoint IDs, nonempty relation evidence, and reject self-edges. | Shared valid fixture round trips; identifier-negative fixture; new Python and TypeScript reflexive-edge assertions. | Self-edge negative gap closed in both current language surfaces. |
| TasksDocumentIndex requires the exact schema identity and version, semantic document identity, closed status, nonempty document text, nonempty source and task inventories, and exact top-level fields. | Closed Tasks schema, configured schema validation, Python semantic reconstruction, TypeScript unknown-field test, valid fixtures, and compatibility schema fingerprint. | Structural wire invariants remain schema-owned and unchanged. |
| Source IDs and task IDs are unique within a document. | New Python and TypeScript duplicate source-ID and task-ID tests derived from `valid-rooted-decomposition.json`. | Demonstrated correlated-identity gap closed in both languages. |

## Graph invariant map

| Enforced invariant | Maintained evidence and independent oracle | Audit result |
| --- | --- | --- |
| Every task source binding resolves to a declared source material. | Existing TypeScript unresolved-binding test and new Python unresolved-reference partition using the rooted fixture. | Python parity gap closed. |
| Every decomposition endpoint resolves to a declared task and each endpoint pair is unique. | Existing duplicate-pair tests in both languages; new unresolved-decomposition endpoint tests in both languages. | Endpoint-resolution gap closed. |
| The decomposition graph is acyclic, has exactly one root, gives every decomposed task at least two children, and reaches every declared task from that root. | Existing Python and TypeScript cycle and unary tests; Python disconnected-task test; rooted shared fixture. Acyclicity plus exactly one root makes a distinct disconnected acyclic component impossible, so reachability is a defensive correlated check rather than a separate constructible partition. | Existing evidence is sufficient; no synthetic fixture added. |
| Every dependency endpoint resolves to a declared task and each endpoint pair is unique. | Existing duplicate-pair tests; new unresolved-dependency endpoint tests in Python and TypeScript. | Endpoint-resolution gap closed. |
| Dependency prerequisite_output exactly matches the prerequisite task outputs and dependent_input exactly matches the dependent task inputs. | Existing positive direct-dependency fixture and prerequisite-output negative tests; new dependent-input negative tests in Python and TypeScript. | Second endpoint-statement gap closed. |
| The dependency graph is acyclic. | New Python and TypeScript reverse-edge cases preserve valid endpoint statements and isolate the cycle diagnostic. | Demonstrated negative-case gap closed. |

## Validation, rendering, and compatibility invariant map

| Enforced invariant | Maintained evidence and independent oracle | Audit result |
| --- | --- | --- |
| Configured Python validation accepts only the Tasks document family and performs strict JSON, schema, semantic, and source-evidence validation in distinct stages. | New non-Tasks-family constructor test; shared duplicate-member fixture; schema safe-integer test; semantic graph tests; source-evidence tests. | Document-family ownership gap closed; validation layers remain distinct. |
| Requirements sources are repository-relative regular non-symlinked files with exact byte count and SHA-256, and cannot escape the repository. | Schema repository_path pattern; Python and TypeScript byte-count, equal-length digest, terminal-file symlink, and linked-parent escape tests. The linked-parent cases use a repository-relative path with no `..` segment and a regular final file whose canonical location is outside the checkout. | Every reachable public source-evidence containment partition is covered without weakening containment. |
| Semantic Markdown and LaTeX are deterministic and configured Markdown output remains under docs/tasks. | Python semantic rendering assertions; exact Markdown and LaTeX compatibility fingerprints; all configured Tasks outputs byte-check; new renderer output-containment test. | Containment gap closed; no generated Task document bytes changed. |
| The Python DevelopmentTask compatibility surface retains historical imports, exact mapping keys, schema bytes, fixture bytes, canonical JSON bytes, and renderer bytes. | `test__task_compatibility.py` fixed pre-family fingerprints and exact import identity. | Existing bounded regression oracle reused unchanged. |
| The TypeScript package remains only the DevelopmentTask document mirror with exact canonical JSON, declarations, exports, validators, fixtures, mirrors, and committed dist output. | `task_compatibility.test.ts`; complete TypeScript suite; typecheck, lint, mirror validation, and dist verification. Explicit absence assertions prohibit Task, ArchitectureTask, and ImplementationTask runtime exports. | Compatibility boundary retained; no independent specialization semantics added. |
| Cross-language canonical JSON bytes agree for the maintained direct-dependency fixture. | Python and TypeScript independently assert canonical length 3213 and SHA-256 `9015c1abf17071c925d18063d3316a50cb7a86caa1eadcf5d86176213cccb2c9`. | Existing exact byte parity oracle reused. |

## Finding dispositions

| Finding | Final disposition | Evidence and consequence |
| --- | --- | --- |
| F-01 Python intrinsic Task and DevelopmentTask negative partitions were incomplete. | NO_ACTION_REQUIRED | Closed by `test__task_family_conformance.py`; no production behavior changed. |
| F-02 Unsupported specialization mapping shape lacked an explicit negative assertion. | NO_ACTION_REQUIRED | Closed for both Python specializations; TypeScript remains intentionally absent. |
| F-03 Duplicate identities, unresolved graph endpoints, dependent-input matching, and dependency cycles lacked full Python/TypeScript parity. | NO_ACTION_REQUIRED | Closed by bounded mutations of existing shared fixtures in both suites. |
| F-04 Validator family ownership, terminal symlink rejection, linked-parent canonical containment, and renderer output containment lacked complete explicit parity. | NO_ACTION_REQUIRED | Closed through public Python and TypeScript validator boundaries plus the Python renderer boundary. |
| F-05 A new generic or specialization wire fixture might appear to improve parity. | NO_ACTION_REQUIRED | Rejected as contrary to the compatibility boundary: generic Task and the two zero-field specializations are Python-owned, while shared fixtures remain DevelopmentTask documents. |
| F-06 Additional invalid fixture files might duplicate current valid documents solely to carry one mutation. | NO_ACTION_REQUIRED | Not justified. Existing fixtures plus one test-local mutation provide smaller independently reviewable evidence and preserve canonical bytes. |
| F-07 Migration conformance might appear required by the superseded completion plan. | NO_ACTION_REQUIRED | The revised task plan preserves the current schema and authoritative Task documents and removes the migration tasks. Any future migration requires a separately authorized contract and new evidence; no migration fixture belongs in this slice. |

Review outcome: `NO_BLOCKING_FINDINGS`. Operator request: `NONE`. This technical outcome is bounded to the audited fixture and conformance slice and does not authorize schema migration, release, publication, Bootstrap integration, or human acceptance.

## Source and test mapping

- `src/python/projectkoios/tasks/base.py`
- `src/python/projectkoios/tasks/docs/index.py`
- `src/python/projectkoios/tasks/docs/validator.py`
- `src/python/projectkoios/tasks/docs/renderer.py`
- `src/python/projectkoios/tasks/specializations.py`
- `tests/projectkoios/tasks/base/test__Task.py`
- `tests/projectkoios/tasks/test__task_family_conformance.py`
- `tests/projectkoios/tasks/specializations/test__TaskSpecializations.py`
- `tests/projectkoios/tasks/docs/test__TasksDocumentIndex.py`
- `tests/projectkoios/tasks/docs/test__TasksDocumentValidator.py`
- `tests/projectkoios/tasks/docs/test__TasksDocumentRenderer.py`
- `tests/projectkoios/tasks/docs/test__task_compatibility.py`
- `src/typescript/projectkoios/tasks/docs/index.ts`
- `src/typescript/projectkoios/tasks/docs/validator.ts`
- `tests/typescript/projectkoios/tasks/docs/task_records.test.ts`
- `tests/typescript/projectkoios/tasks/docs/tasks_document_index.test.ts`
- `tests/typescript/projectkoios/tasks/docs/tasks_document_validator.test.ts`
- `tests/typescript/projectkoios/tasks/docs/task_compatibility.test.ts`
- `fixtures/tasks/valid-rooted-decomposition.json`
- `fixtures/tasks/valid-direct-dependency.json`
- `fixtures/tasks/source-evidence/valid.json`
- `fixtures/tasks/invalid-identifiers.json`
- `fixtures/tasks/duplicate-member.json`
- `specs/json/tasks/schema/v0/schema.json`
- `specs/json/architecture/projectkoios/tasks/compatibility/index.json`
