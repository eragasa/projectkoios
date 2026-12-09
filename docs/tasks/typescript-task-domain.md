<!-- Generated from specs/json/tasks/typescript-task-domain.json. -->

# Establish the TypeScript task domain

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/typescript-task-domain.json`](../../specs/json/tasks/typescript-task-domain.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/typescript-task-domain.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.typescript-task-domain`
- Document version: `0.4.0`
- Status: **Accepted**
- Source SHA-256: `86d80ca5207b5bc63cd77db751ebee0f40160c154566cc50c3662e658c418b71`

## Purpose

Implement and verify bounded TypeScript source mirrors of the current Project Koios serialization foundation and task semantic model, and expose canonical repository identities and their immutable worktree-to-Tasks association through narrow exact-commit-consumable subpaths.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.typescript-task-domain#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `task-document-schema` | specs/json/tasks/schema/v0/schema.json | `395241e4dcf85f8d8fe1329d38046dddc8c1710991832f1a2f39652e1bf3c2a8` | 6891 |
| `task-semantics` | python/src/projectkoios/tasks/docs/index.py | `f8ad939e0080ca90dba536246463bc4e1bd9bcd7b9e8b571447d18c0e31d2a91` | 45713 |
| `task-validator` | python/src/projectkoios/tasks/docs/validator.py | `473d33e3df304eb1839a3f16c27dc4fea183afcbf7e14b1b9b84ff76ac4669e3` | 5117 |
| `typescript-code-policy` | specs/json/policy/typescript/code.json | `df6745ae5fe74440640a82a375cb6a91f90d78347b0bca62ffa016e4a9611f37` | 24090 |
| `typescript-testing-policy` | specs/json/policy/typescript/testing.json | `30e9a336f53888157e201ac3336b2eefb2689136d68fb41001e36cfa123b0070` | 18534 |
| `product-architecture` | specs/json/architecture/_system/product/index.json | `fecf9143525adb476b929c1c6c08a44cffc299482416ec1bea7817cf80dfab91` | 4393 |
| `continuity-and-authorization-policy` | specs/json/policy/tasks/continuity-and-handoff.json | `20dd5223b59ca2fdde8a86ae2c9a87bef023069a6d5b568d386fde5bb90fb8a8` | 17104 |
| `specialized-task-plan` | specs/json/tasks/development/task-specialization/index.json | `0edbaee341038bda525eb0296da3231c6bd4907bfb86776ab98611b9a4a37611` | 37830 |
| `serialization-contracts` | python/src/projectkoios/serialization/contracts.py | `f2e287950a2fdd94c1a54af16363ee0b43bcfa96777e3203ddf1be49eec4885b` | 1894 |
| `serialization-enums` | python/src/projectkoios/serialization/enums.py | `0a52b766ede904288017318e1231089181564716fdfc0479f2c04022ef6638bc` | 1485 |
| `serialization-lists` | python/src/projectkoios/serialization/lists.py | `b4863069ef4a5bd1f60bf1e6026575374c9d264e8c931cdec8fa2429a2859b23` | 991 |
| `serialization-mapping-json` | python/src/projectkoios/serialization/mapping_json.py | `90046f57a7fb6ae5797b24bdfc75fbf5347bea58900001f49da495fb1d1f3a10` | 2937 |
| `serialization-records` | python/src/projectkoios/serialization/records.py | `65a058689db82358d0a16a311db8221db8773d20a155d2a7d6587da24859f874` | 13722 |
| `serialization-typed-values` | python/src/projectkoios/serialization/typed_values.py | `1f74e3689d0e073df7af139a372b52e7a13196741f8dfa54411f6ad3a99896fd` | 5434 |
| `serialization-list-tests` | python/test/projectkoios/serialization/test__DataList.py | `cf0b2e6d72442fa069565b40ccc8d153e275d37566bfa083489bd0e28d946fb5` | 762 |
| `serialization-enum-tests` | python/test/projectkoios/serialization/test__StrWireEnum.py | `fddf98d7e9781306a4a1bc00c2bee09253289751f3a4efbcb31e384bd0dbd92b` | 2574 |
| `serialization-codec-tests` | python/test/projectkoios/serialization/test__TypedJsonValueCodec.py | `512610cc79e49933c9e57b9a0202a9037f6340a76f355825fc260ba425c1e765` | 1937 |
| `repository-semantics` | python/src/projectkoios/repository/base.py | `fedf2caced509cd727bc085ba473ac9ace462aa4fb7ed65603f8529ac641bee6` | 644 |
| `repository-architecture` | specs/json/architecture/projectkoios/repository/base/index.json | `0357d62aeeaaaf1f0138084bec6f9480840cb518145f237519e7e1ed82200e04` | 2273 |
| `repository-tests` | python/test/projectkoios/repository/base/test__Repository.py | `63eed9cf4e504e70f27028835fe414935ee993366394b61bf7dbb349473ef7ce` | 2637 |
| `repository-worktree-tests` | python/test/projectkoios/repository/base/test__RepositoryWorktree.py | `f159076dd95afce92d5a5ffce0ff94d2b01a023028827af97f28d84492f6459f` | 3852 |
| `repository-worktree-snapshot-semantics` | python/src/projectkoios/repository/worktree.py | `cb68f03f57f1b8bdd99479a8468ea334282b71dd825b14a0b7239bef2dd5a9fa` | 1327 |
| `repository-worktree-snapshot-architecture` | specs/json/architecture/projectkoios/repository/worktree/index.json | `d918056a9e59b96c2c6a6340148a0a57c44ce020319ce1f4b1dddc52dad534a9` | 2314 |
| `repository-worktree-snapshot-tests` | python/test/projectkoios/repository/worktree/test__RepositoryWorktreeSnapshot.py | `6585ca710949e27aafdbc741666a15012d8fd22feb69d75f7994a0e4d4353510` | 3956 |

## Tasks

### `establish-typescript-task-domain` — Establish the TypeScript task domain

Provide one private commit-consumable TypeScript package that mirrors canonical Python serialization and task boundaries and exposes canonical repository identities plus their explicit worktree-to-Tasks association through narrow subpaths.

- Value: `cross-language-integrity`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current authoritative Tasks JSON contract), `task-semantics` (Canonical Python task records and graph semantics), `task-validator` (Canonical Python schema and source-evidence validation), `typescript-code-policy` (TypeScript object, module, package, and validation rules), `typescript-testing-policy` (TypeScript fixtures, conformance, and test evidence rules), `product-architecture` (Mothership and owner-repository boundary), `continuity-and-authorization-policy` (Task continuity and explicit external-action authority), `specialized-task-plan` (Current downstream TypeScript conformance boundary and non-goals), `serialization-contracts` (Canonical Python JSON serializer contracts), `serialization-enums` (Canonical Python string-wire enum behavior), `serialization-lists` (Canonical Python immutable list behavior), `serialization-mapping-json` (Canonical Python mapping JSON boundaries), `serialization-records` (Canonical Python typed-record pipeline), `serialization-typed-values` (Canonical Python typed-value codec), `serialization-list-tests` (Canonical Python immutable-list evidence), `serialization-enum-tests` (Canonical Python enum and record evidence), `serialization-codec-tests` (Canonical Python typed-codec evidence), `repository-semantics` (Canonical Python repository identity records), `repository-architecture` (Canonical repository identity architecture), `repository-tests` (Canonical Repository evidence), `repository-worktree-tests` (Canonical RepositoryWorktree evidence), `repository-worktree-snapshot-semantics` (Canonical Python RepositoryWorktreeSnapshot aggregate), `repository-worktree-snapshot-architecture` (Canonical RepositoryWorktreeSnapshot architecture), `repository-worktree-snapshot-tests` (Canonical Python RepositoryWorktreeSnapshot evidence)

#### Inputs

- Current authoritative Tasks JSON contract.
- Canonical Python task records and graph semantics.
- Canonical Python schema and source-evidence validation.
- Current TypeScript code and testing policies.

#### Outputs

- Verified private @projectkoios/tasks package source, declarations, and package inspection evidence.
- Shared language-neutral task conformance fixtures exercised by Python and TypeScript.
- Current authoritative architecture JSON and generated Markdown for the TypeScript task slice.
- Canonical TypeScript Repository and RepositoryWorktree identities through @projectkoios/tasks/repository/base.
- Canonical Python and TypeScript RepositoryWorktreeSnapshot values and the @projectkoios/tasks/repository/worktree export.

#### Changes

- Source-mirror the authoritative Python serialization modules under src/typescript/projectkoios/serialization without an index module.
- Mirror the eight authorized task-domain and validation classes under src/typescript.
- Add exact snake_case fromMapping and toMapping boundaries without a general TypeScript framework.
- Enforce Python-equivalent intrinsic, graph, schema, containment, and source-evidence semantics.
- Add bounded private npm package tooling and explicit docs and validator exports.
- Add shared fixtures, mapped tests, architecture, and full package validation.
- Expose only the canonical repository/base TypeScript module through one explicit package subpath.
- Add the source-mirrored RepositoryWorktreeSnapshot aggregate without adding task state to path-free Repository identity.

#### Acceptance

- The TypeScript serialization module tree mirrors contracts.py, enums.py, lists.py, mapping_json.py, records.py, and typed_values.py directly.
- Python and TypeScript reconstruct the same authoritative fixtures to equal snake_case mappings.
- The TypeScript model rejects the same identifier, binding, decomposition, dependency, and source-evidence failures as Python.
- The canonical byte_count maximum is 9007199254740991 in schema, Python, and TypeScript.
- The package is consumable by exact Git commit and npm pack inspection passes without registry publication.
- No task record, graph relation, package, or validator grants execution, scheduling, merge, release, or publication authority.
- The exact @projectkoios/tasks/repository/base export resolves committed JavaScript and declarations without exposing serialization internals.
- RepositoryWorktreeSnapshot composes one exact RepositoryWorktree with an immutable source-ordered unique-task inventory and performs no discovery or mutation.

#### Non-goals

- Serialization behavior beyond the authoritative Python serialization modules, or a generic document, data-object, or workflow framework.
- TypeScript Markdown or LaTeX task rendering.
- Bootstrap application transport or task-view changes in this owner task.
- Npm registry publication, release tagging, deployment, or compatibility migration machinery.

### `mirror-serialization-foundation` — Mirror the serialization foundation

Source-mirror the authoritative Python serialization contracts, enum conversion, immutable list, typed-value codec, mapping JSON, and typed-record modules in TypeScript.

- Value: `cross-language-integrity`
- Estimated size: `medium`
- Requirements bindings: `serialization-contracts` (Canonical Python JSON serializer contracts), `serialization-enums` (Canonical Python string-wire enum behavior), `serialization-lists` (Canonical Python immutable list behavior), `serialization-mapping-json` (Canonical Python mapping JSON boundaries), `serialization-records` (Canonical Python typed-record pipeline), `serialization-typed-values` (Canonical Python typed-value codec), `serialization-list-tests` (Canonical Python immutable-list evidence), `serialization-enum-tests` (Canonical Python enum and record evidence), `serialization-codec-tests` (Canonical Python typed-codec evidence)

#### Inputs

- Canonical Python serialization modules.
- Canonical Python serialization tests.
- TypeScript code and testing policies.

#### Outputs

- TypeScript serialization source mirror and mapped tests.

#### Changes

- Mirror each Python serialization module to the same TypeScript namespace and module stem.
- Preserve canonical UTF-8 JSON bytes, sorted keys, terminal newline, tuple envelopes, duplicate-member rejection, finite-number enforcement, mapping-root validation, string-wire conversion, and typed-record dictionary and JSON boundaries.
- Use the #projectkoios source namespace for cross-namespace imports instead of filesystem traversal.

#### Acceptance

- Every authoritative Python serialization module has one TypeScript sibling module with mapped behavior.
- TypedJsonValueCodec distinguishes immutable tuple arrays from ordinary arrays, preserves the reserved tuple envelope, and rejects unsupported values and malformed JSON.
- BaseTypedRecord supplies toDict, fromDict, toJson, and fromJson while concrete records retain mapping ownership.
- Mapped TypeScript tests cover the maintained Python serialization evidence.

#### Non-goals

- Add an index.ts module or aggregate serialization exports.
- Add persistence, filesystem, network, scientific-array, unit, sparse-matrix, or registry behavior.
- Change the authoritative Python serialization contracts.

### `mirror-task-semantic-model` — Mirror the task semantic model

Implement the authorized immutable task records and strict configured validator with Python-equivalent semantics.

- Value: `semantic-parity`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current authoritative Tasks JSON contract), `task-semantics` (Canonical Python task records and graph semantics), `task-validator` (Canonical Python schema and source-evidence validation), `typescript-code-policy` (TypeScript object, module, package, and validation rules), `typescript-testing-policy` (TypeScript fixtures, conformance, and test evidence rules), `product-architecture` (Mothership and owner-repository boundary), `continuity-and-authorization-policy` (Task continuity and explicit external-action authority), `specialized-task-plan` (Current downstream TypeScript conformance boundary and non-goals), `serialization-records` (Canonical Python typed-record pipeline), `serialization-mapping-json` (Canonical Python mapping JSON boundaries), `serialization-typed-values` (Canonical Python typed-value codec)

#### Inputs

- TypeScript serialization source mirror and mapped tests.
- Current authoritative Tasks JSON contract.
- Canonical Python task records and graph semantics.
- Canonical Python schema and source-evidence validation.

#### Outputs

- TypeScript task-domain semantic classes and strict validator.

#### Changes

- Implement TaskSourceMaterial, TaskSourceBinding, DevelopmentTask, TaskDecompositionEdge, TaskDependencyEdge, and TasksDocumentIndex.
- Implement ValidatedTasksDocument and TasksDocumentValidator as the bounded Node validation boundary.
- Preserve exact snake_case mapping fields while permitting idiomatic readonly TypeScript instance properties.
- Reject duplicate JSON members and unsafe source or schema files before semantic reconstruction.

#### Acceptance

- Every public class validates complete state at construction or fromMapping.
- TasksDocumentIndex enforces source binding, rooted decomposition, direct dependency evidence, endpoint uniqueness, and graph acyclicity.
- TasksDocumentValidator returns exact source bytes and verifies every declared source material against contained regular files.
- TasksDocumentIndex reuses the mirrored BaseTypedRecord dictionary and canonical-JSON pipeline.

#### Non-goals

- Generic document rendering or a universal runtime base class.
- Ambient task discovery, task storage, or mutable execution state.

### `verify-cross-language-task-conformance` — Verify cross-language task conformance

Exercise Python and TypeScript against the same maintained task mappings and source-evidence fixtures.

- Value: `conformance`
- Estimated size: `large`
- Requirements bindings: `task-document-schema` (Current authoritative Tasks JSON contract), `task-semantics` (Canonical Python task records and graph semantics), `task-validator` (Canonical Python schema and source-evidence validation), `typescript-code-policy` (TypeScript object, module, package, and validation rules), `typescript-testing-policy` (TypeScript fixtures, conformance, and test evidence rules), `product-architecture` (Mothership and owner-repository boundary), `continuity-and-authorization-policy` (Task continuity and explicit external-action authority), `specialized-task-plan` (Current downstream TypeScript conformance boundary and non-goals), `serialization-list-tests` (Canonical Python immutable-list evidence), `serialization-enum-tests` (Canonical Python enum and record evidence), `serialization-codec-tests` (Canonical Python typed-codec evidence)

#### Inputs

- TypeScript task-domain semantic classes and strict validator.
- Current Python task semantic and validator implementation.

#### Outputs

- Cross-language task conformance fixtures and mapped verification evidence.

#### Changes

- Promote task fixtures to a language-neutral owner path.
- Add valid and invalid mapping, graph, duplicate-member, and exact source-evidence cases.
- Run both language suites against the same fixture bytes.

#### Acceptance

- Both languages preserve exact snake_case mappings for every public semantic record.
- Both languages reject the maintained invalid semantic and source-evidence fixtures.
- Fixture ownership is not duplicated under language-specific test trees.

#### Non-goals

- Scientific, release, or publication acceptance evidence.
- A generated compatibility matrix or persistent conformance service.

### `export-repository-identities` — Export the TypeScript repository identities

Make the canonical TypeScript Repository and RepositoryWorktree source mirror consumable from one explicit private-package subpath.

- Value: `owner-consumption`
- Estimated size: `small`
- Requirements bindings: `repository-semantics` (Canonical Python repository identity records), `repository-architecture` (Canonical repository identity architecture), `repository-tests` (Canonical Repository evidence), `repository-worktree-tests` (Canonical RepositoryWorktree evidence), `typescript-code-policy` (TypeScript object, module, package, and validation rules), `typescript-testing-policy` (TypeScript fixtures, conformance, and test evidence rules), `product-architecture` (Mothership and owner-repository boundary), `continuity-and-authorization-policy` (Task continuity and explicit external-action authority)

#### Inputs

- Canonical Python repository identity records.
- Canonical TypeScript repository/base source mirror.
- Current package and repository architecture.

#### Outputs

- Public @projectkoios/tasks/repository/base package subpath with committed JavaScript and declarations.

#### Changes

- Add exactly one ./repository/base package export for the existing source-mirrored module.
- Map the export to committed dist/typescript/projectkoios/repository/base declarations and JavaScript.
- Add package metadata, architecture, direct export, and exact-Git-consumer evidence.

#### Acceptance

- The export spelling is exactly @projectkoios/tasks/repository/base.
- Repository and RepositoryWorktree are the only public classes from the subpath.
- A clean exact-commit consumer imports both classes without dependency lifecycle scripts.
- Serialization internals remain unexported and repository semantics remain unchanged.

#### Non-goals

- Rename the @projectkoios/tasks package or create another package.
- Export serialization internals, Git behavior, provider behavior, discovery, or mutation operations.
- Add a generic framework, compatibility facade, registry publication, or release machinery.

### `snapshot-repository-worktree-tasks` — Snapshot repository worktree Tasks documents

Implement one immutable source-mirrored RepositoryWorktreeSnapshot value in Python and TypeScript and expose the TypeScript value through one exact package subpath.

- Value: `repository-worktree-snapshot`
- Estimated size: `small`
- Requirements bindings: `repository-worktree-snapshot-semantics` (Canonical Python RepositoryWorktreeSnapshot aggregate), `repository-worktree-snapshot-architecture` (Canonical RepositoryWorktreeSnapshot architecture), `repository-worktree-snapshot-tests` (Canonical Python RepositoryWorktreeSnapshot evidence), `repository-semantics` (Canonical Python repository identity records), `repository-architecture` (Canonical repository identity architecture), `task-semantics` (Canonical Python task records and graph semantics), `typescript-code-policy` (TypeScript object, module, package, and validation rules), `typescript-testing-policy` (TypeScript fixtures, conformance, and test evidence rules)

#### Inputs

- Canonical Repository and RepositoryWorktree identities.
- Canonical TasksDocumentIndex semantics.
- RepositoryWorktreeSnapshot architecture and mapped evidence.

#### Outputs

- Python and TypeScript RepositoryWorktreeSnapshot implementations with mapped tests.
- Public @projectkoios/tasks/repository/worktree package subpath with committed JavaScript and declarations.

#### Changes

- Add projectkoios.repository.worktree in Python and TypeScript with identical module and class names.
- Compose worktree and source-ordered tasks without changing Repository or RepositoryWorktree.
- Enforce exact represented types, immutable records, and unique document IDs while allowing an empty inventory.
- Export Python RepositoryWorktreeSnapshot from projectkoios.repository and TypeScript RepositoryWorktreeSnapshot from ./repository/worktree.

#### Acceptance

- Python uses fields worktree: RepositoryWorktree and tasks: tuple[TasksDocumentIndex, ...].
- TypeScript uses readonly worktree: RepositoryWorktree and tasks: readonly TasksDocumentIndex[].
- Both implementations preserve source order, allow emptiness, reject duplicate document IDs, and are frozen at runtime.
- The exact @projectkoios/tasks/repository/worktree Git-consumer import succeeds without lifecycle scripts.

#### Non-goals

- Add filesystem discovery, Git commands, rendering, transport DTOs, workflow, mutation, or Bootstrap view semantics.
- Add a mutable or implicit Repository.tasks field.
- Expose serialization internals or rename the package.

### `package-typescript-task-domain` — Package the TypeScript task domain

Expose the verified task semantics through a private exact-commit-consumable package with current architecture and deterministic package inspection.

- Value: `owner-consumption`
- Estimated size: `medium`
- Requirements bindings: `task-document-schema` (Current authoritative Tasks JSON contract), `task-semantics` (Canonical Python task records and graph semantics), `task-validator` (Canonical Python schema and source-evidence validation), `typescript-code-policy` (TypeScript object, module, package, and validation rules), `typescript-testing-policy` (TypeScript fixtures, conformance, and test evidence rules), `product-architecture` (Mothership and owner-repository boundary), `continuity-and-authorization-policy` (Task continuity and explicit external-action authority), `specialized-task-plan` (Current downstream TypeScript conformance boundary and non-goals), `repository-semantics` (Canonical Python repository identity records), `repository-architecture` (Canonical repository identity architecture), `repository-tests` (Canonical Repository evidence), `repository-worktree-tests` (Canonical RepositoryWorktree evidence), `repository-worktree-snapshot-semantics` (Canonical Python RepositoryWorktreeSnapshot aggregate), `repository-worktree-snapshot-architecture` (Canonical RepositoryWorktreeSnapshot architecture), `repository-worktree-snapshot-tests` (Canonical Python RepositoryWorktreeSnapshot evidence)

#### Inputs

- TypeScript task-domain semantic classes and strict validator.
- Cross-language task conformance fixtures and mapped verification evidence.
- Public @projectkoios/tasks/repository/base package subpath with committed JavaScript and declarations.
- Public @projectkoios/tasks/repository/worktree package subpath with committed JavaScript and declarations.

#### Outputs

- Verified private @projectkoios/tasks package source, declarations, and package inspection evidence.
- Current authoritative architecture JSON and generated Markdown for the TypeScript task slice.

#### Changes

- Add the minimal ESM build, lint, typecheck, test, and package metadata required by the owner repository.
- Export browser-safe task semantics separately from the Node-only validator.
- Restrict installed package contents to built declarations, JavaScript, schema, and shared fixtures.
- Document the source, class, validation, fixture, and package boundaries in authoritative Architecture JSON.
- Expose the narrow repository/base identity subpath without exporting serialization internals.
- Expose the narrow repository/worktree aggregate subpath without discovery or mutation behavior.

#### Acceptance

- Clean install, lint, typecheck, test, build, and npm pack dry-run pass.
- The package can be installed from an exact Project Koios Git commit without publishing to a registry.
- The package exports no Bootstrap, React, TypeBox, workflow, or rendering implementation.
- Package inspection and exact-Git-consumer evidence include @projectkoios/tasks/repository/base.
- Package inspection and exact-Git-consumer evidence include @projectkoios/tasks/repository/worktree.

#### Non-goals

- Npm publication, semantic release, tag creation, deployment, or Bootstrap integration.
- A monorepo framework or general JavaScript foundation package.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `establish-typescript-task-domain` | `mirror-serialization-foundation` | Provides the authoritative serialization foundation reused by the task document mirror. |
| `establish-typescript-task-domain` | `mirror-task-semantic-model` | Implements the bounded owner semantic and validation boundary. |
| `establish-typescript-task-domain` | `verify-cross-language-task-conformance` | Provides shared fixture evidence that the language implementations conform. |
| `establish-typescript-task-domain` | `export-repository-identities` | Makes the canonical repository identity mirror consumable without broadening repository semantics. |
| `establish-typescript-task-domain` | `snapshot-repository-worktree-tasks` | Associates one exact worktree with already reconstructed Tasks documents without changing repository identity. |
| `establish-typescript-task-domain` | `package-typescript-task-domain` | Makes the verified owner boundary consumable without a registry release. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `mirror-serialization-foundation` | TypeScript serialization source mirror and mapped tests. | `mirror-task-semantic-model` | TypeScript serialization source mirror and mapped tests. | The TypeScript task document reuses the source-mirrored typed-record and canonical-JSON boundaries. |
| `mirror-task-semantic-model` | TypeScript task-domain semantic classes and strict validator. | `verify-cross-language-task-conformance` | TypeScript task-domain semantic classes and strict validator. | Cross-language conformance tests exercise the implemented TypeScript boundary. |
| `export-repository-identities` | Public @projectkoios/tasks/repository/base package subpath with committed JavaScript and declarations. | `package-typescript-task-domain` | Public @projectkoios/tasks/repository/base package subpath with committed JavaScript and declarations. | Final package inspection covers every intentional public subpath. |
| `snapshot-repository-worktree-tasks` | Public @projectkoios/tasks/repository/worktree package subpath with committed JavaScript and declarations. | `package-typescript-task-domain` | Public @projectkoios/tasks/repository/worktree package subpath with committed JavaScript and declarations. | Final package inspection covers the explicit repository/worktree aggregate export. |
| `verify-cross-language-task-conformance` | Cross-language task conformance fixtures and mapped verification evidence. | `package-typescript-task-domain` | Cross-language task conformance fixtures and mapped verification evidence. | The consumable package is inspected only after its shared conformance evidence passes. |
