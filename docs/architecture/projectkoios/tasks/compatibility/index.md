<!-- Generated from specs/json/architecture/projectkoios/tasks/compatibility/index.json. -->

# Task-family API and compatibility contract

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/compatibility/index.json`](../../../../../specs/json/architecture/projectkoios/tasks/compatibility/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/compatibility/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.compatibility`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `c4b14a3e7cbc18a7f6023957142ffbdf08b6ed9433741166921c52f21f5ae3b4`

## Versioned baseline

The compatibility contract `projectkoios.tasks.development-task-wire@0` freezes the combined DevelopmentTask behavior that existed at mothership revision `47985138029deab550a91868487af3efbf24b04f` before Task, ArchitectureTask, and ImplementationTask were introduced. It is the continuing wire baseline for current Python and TypeScript consumers; it does not create another schema, package, provider, historical implementation, or migration requirement.

The contract continues to use Tasks schema identity `https://projectkoios.com/specs/json/tasks/schema/v0/schema.json` with `schema_version` 1. The private TypeScript package remains version `0.0.0` and exact-Git-consumable; that package version is not a release or publication claim.

## Canonical public contract

| Surface | Supported contract |
| --- | --- |
| Python Task family | `projectkoios.tasks.Task`, `projectkoios.tasks.DevelopmentTask`, `projectkoios.tasks.ArchitectureTask`, and `projectkoios.tasks.ImplementationTask` are the canonical public class imports. |
| Historical Python import | `projectkoios.tasks.docs.index.DevelopmentTask` remains the canonical defining-module import and is identical to `projectkoios.tasks.DevelopmentTask`. |
| Schema | `https://projectkoios.com/specs/json/tasks/schema/v0/schema.json`, `schema_version` 1, remains the only current Task document wire schema. |
| Python specialization semantics | Task owns the generic semantic fields. DevelopmentTask retains the combined wire fields. ArchitectureTask and ImplementationTask add canonical semantic class identities but no fields, mapping keys, discriminators, validation rules, or wire shape. |
| TypeScript | `@projectkoios/tasks/docs` and `@projectkoios/tasks/docs/validator` remain the DevelopmentTask document compatibility mirror. TypeScript exports no independent Task, ArchitectureTask, or ImplementationTask semantics. |

## Frozen compatibility surfaces

| Surface | Compatibility guarantee |
| --- | --- |
| Authoritative Tasks JSON | Maintained Task JSON remains on the closed schema with required fields, snake_case names, current meanings, schema identity, and schema_version 1. Canonical serialization remains stable for unchanged mappings; plan-content revisions remain ordinary authoritative document edits, not wire migration. |
| Python DevelopmentTask | `projectkoios.tasks.docs.index.DevelopmentTask` remains the canonical historical import and `projectkoios.tasks.DevelopmentTask` resolves to the same class. Its combined fields, validation outcomes, exact mapping keys, source order, and canonical JSON behavior remain the baseline. |
| Python documents | TasksDocumentIndex reconstruction, graph validation, source-evidence validation, Markdown rendering, LaTeX rendering, and configured renderer behavior retain their current contracts. Unchanged inputs retain canonical output bytes, and maintained compatibility fixtures retain their checked-in bytes. |
| Python Task family | Task, ArchitectureTask, and ImplementationTask are canonical semantic class identities. They do not change the combined DevelopmentTask document wire shape; the two specializations add no fields, mapping keys, discriminators, or validation rules. |
| TypeScript mirror | `@projectkoios/tasks/docs` and `@projectkoios/tasks/docs/validator` retain the current DevelopmentTask mirror, declarations, runtime exports, validators, mappings, canonical JSON, fixtures, and committed dist artifacts. |
| Package exports | The existing `./docs`, `./docs/validator`, `./schema`, and `./fixtures/*` compatibility entry points remain supported. Unrelated repository entry points remain outside this bounded compatibility contract. |

## TypeScript mirror boundary

- TypeScript remains a compatibility mirror of the combined DevelopmentTask document surface rather than an independent Task-specialization authority.
- The TypeScript runtime does not add Task, ArchitectureTask, ImplementationTask, specialization discriminators, or specialization-only validation.
- A future TypeScript specialization surface requires an explicit owner contract and separately authorized compatibility change; Python class additions alone do not silently expand the TypeScript wire contract.

## Regression fingerprints

The fingerprints below were independently established from revision `47985138029deab550a91868487af3efbf24b04f` and the maintained `valid-direct-dependency.json` fixture. They are bounded regression oracles for exact representation; they do not establish release, migration, or human acceptance.

| Artifact | Bytes | SHA-256 |
| --- | --- | --- |
| Tasks schema v0 | 6891 | `395241e4dcf85f8d8fe1329d38046dddc8c1710991832f1a2f39652e1bf3c2a8` |
| valid-direct-dependency source fixture | 3213 | `f32bcf3b0dfa6ef4b507a66c9c35f51bed280c156209035db8c30f95fa71c3ef` |
| Canonical JSON reconstructed from that fixture | 3213 | `9015c1abf17071c925d18063d3316a50cb7a86caa1eadcf5d86176213cccb2c9` |
| Markdown rendered from that fixture | 2445 | `30283844e091fa074bf43b6fbc59f3c0b55d106dc68b117cf9907beea8f33fa6` |
| LaTeX rendered from that fixture | 3336 | `dad3608fc9c4bead64a95f96d6907a5abdc2489a2496aa16c62f1c67b60fffff` |
| TypeScript docs declarations | 5120 | `1dec7bb0752ba3b1295aad0f1a92896300b5b4d39fd004fc776b43c7e9e6d8c4` |
| TypeScript validator declarations | 1124 | `5a050bfcb5221480808bfe4825534981dea58f1666a9bc9166284a4cd629dc76` |

## Compatibility change boundary

- No current consumer must migrate merely because the Python class hierarchy includes Task, ArchitectureTask, and ImplementationTask.
- Known first-party consumers pin a reviewed exact mothership revision and adapt only application boundaries when required.
- Unknown external consumers continue under the current compatibility baseline; exhaustive discovery is not a prerequisite for the current contract.
- Changing schema identity, schema_version, DevelopmentTask fields, mapping keys, canonical serialization of unchanged mappings, same-input renderer behavior, validators, compatibility fixtures, declarations, or package exports requires a separately reviewed compatibility contract and explicit authorization.
- No Task-family schema or authoritative document migration is planned. This contract does not authorize package publication, release, Bootstrap mutation, or other cross-repository changes.

## Exact-revision consumer contract

- An exact consumer pin is a full reviewed mothership Git commit containing the canonical Python API, schema, fixtures, conformance evidence, and committed TypeScript artifacts required by that consumer.
- The completion report records the exact commit after validation; the contract document does not contain a self-referential commit hash.
- Consumers import canonical mothership behavior and do not copy Task classes, schemas, validators, renderers, fixtures, or compatibility logic into another authority.
- Bootstrap integration remains blocked until Bootstrap separately revises its authoritative plan to remove the superseded migration prerequisite. That cross-repository mutation is outside this contract task.
- An exact Git pin is a reproducibility and compatibility identity, not a package release, publication, deployment, or human-acceptance claim.

## Source and test mapping

- `specs/json/tasks/schema/v0/schema.json`
- `src/python/projectkoios/tasks/base.py`
- `tests/projectkoios/tasks/base/test__Task.py`
- `tests/projectkoios/tasks/specializations/test__TaskSpecializations.py`
- `src/python/projectkoios/tasks/docs/index.py`
- `src/python/projectkoios/tasks/docs/validator.py`
- `src/python/projectkoios/tasks/docs/renderer.py`
- `src/python/projectkoios/tasks/__init__.py`
- `src/python/projectkoios/tasks/specializations.py`
- `src/typescript/projectkoios/tasks/docs/index.ts`
- `src/typescript/projectkoios/tasks/docs/validator.ts`
- `fixtures/tasks/valid-direct-dependency.json`
- `tests/projectkoios/tasks/docs/test__task_compatibility.py`
- `tests/typescript/projectkoios/tasks/docs/task_compatibility.test.ts`
- `package.json`
- `dist/typescript/projectkoios/tasks/docs/`
- `specs/json/tasks/development/task-specialization/index.json`
- `specs/json/architecture/projectkoios/tasks/conformance/index.json`
- `tests/projectkoios/tasks/test__task_family_conformance.py`
