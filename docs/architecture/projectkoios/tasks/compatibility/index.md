<!-- Generated from specs/json/architecture/projectkoios/tasks/compatibility/index.json. -->

# Task-family compatibility baseline

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/compatibility/index.json`](../../../../../specs/json/architecture/projectkoios/tasks/compatibility/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/compatibility/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.compatibility`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `b12d8d3d81db714d75289ef44ad934ea23222c682587185647d41117a1681b12`

## Versioned baseline

The compatibility contract `projectkoios.tasks.development-task-wire@0` freezes the combined DevelopmentTask behavior that existed at mothership revision `47985138029deab550a91868487af3efbf24b04f` before Task, ArchitectureTask, and ImplementationTask were introduced. It is the migration baseline for current Python and TypeScript consumers; it does not create another schema, package, provider, or historical implementation.

The baseline continues to use Tasks schema identity `https://projectkoios.com/specs/json/tasks/schema/v0/schema.json` with `schema_version` 1. The Python distribution and private TypeScript package share repository release version `0.2.0` and remain exact-Git-consumable. The private package is not published to npm, and the package version does not grant publication authority.

## Frozen compatibility surfaces

| Surface | Compatibility guarantee |
| --- | --- |
| Authoritative Tasks JSON | This compatibility slice does not rewrite maintained Task JSON. The closed schema, required fields, snake_case names, field meanings, schema identity, schema_version 1, and canonical bytes for an unchanged mapping remain stable until an explicit versioned migration. |
| Python DevelopmentTask | `projectkoios.tasks.docs.index.DevelopmentTask` remains the canonical historical import and `projectkoios.tasks.DevelopmentTask` resolves to the same class. Its combined fields, validation outcomes, exact mapping keys, source order, and canonical JSON behavior remain the baseline. |
| Python documents | TasksDocumentIndex reconstruction, graph validation, source-evidence validation, Markdown rendering, LaTeX rendering, and configured renderer behavior retain their current contracts. Unchanged inputs retain canonical output bytes, and maintained compatibility fixtures retain their checked-in bytes. |
| Python Task family | Task supplies inherited implementation structure only. ArchitectureTask and ImplementationTask add no fields, mapping keys, discriminators, validation rules, or wire semantics to DevelopmentTask. |
| TypeScript mirror | `@projectkoios/tasks/docs` and `@projectkoios/tasks/docs/validator` retain the current DevelopmentTask mirror, declarations, runtime exports, validators, mappings, canonical JSON, fixtures, and committed dist artifacts. |
| Package exports | The existing `./docs`, `./docs/validator`, `./schema`, and `./fixtures/*` compatibility entry points remain supported. Release 0.2.0 adds `./semantic` as a DataObject-only semantic-document entry point without changing those Task compatibility exports. |

## TypeScript mirror boundary

- TypeScript remains a compatibility mirror of the combined DevelopmentTask document surface rather than an independent Task-specialization authority.
- The TypeScript runtime does not add Task, ArchitectureTask, ImplementationTask, specialization discriminators, or specialization-only validation.
- The `./semantic` export mirrors semantic-document DataObjects only. It does not add TypeScript renderers, mapping codecs, schema generation, extraction, layout, workflow, or publication behavior.
- A future TypeScript Task-specialization surface requires an explicit owner contract and versioned migration; Python class additions alone do not silently expand the TypeScript Task wire contract.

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

## Migration boundary

- No current consumer must migrate merely because the Python inheritance hierarchy now includes Task, ArchitectureTask, and ImplementationTask.
- Known first-party consumers encountered during later implementation work must pin a reviewed mothership revision and receive explicit migration treatment when a compatibility surface changes.
- Unknown external consumers are an accepted risk for a future versioned breaking change; exhaustive discovery is not a prerequisite for the current baseline.
- Changing schema identity, schema_version, DevelopmentTask fields, mapping keys, canonical serialization of unchanged mappings, same-input renderer behavior, validators, compatibility fixtures, declarations, or package exports requires a separately reviewed migration contract.
- This baseline does not authorize schema or document migration, package publication, release, Bootstrap integration, or cross-repository mutation.

## Source and test mapping

- `specs/json/tasks/schema/v0/schema.json`
- `python/src/projectkoios/tasks/docs/index.py`
- `python/src/projectkoios/tasks/docs/validator.py`
- `python/src/projectkoios/tasks/docs/renderer.py`
- `python/src/projectkoios/tasks/__init__.py`
- `python/src/projectkoios/tasks/specializations.py`
- `typescript/src/projectkoios/tasks/docs/index.ts`
- `typescript/src/projectkoios/tasks/docs/validator.ts`
- `fixtures/tasks/valid-direct-dependency.json`
- `python/test/projectkoios/tasks/docs/test__task_compatibility.py`
- `typescript/tests/projectkoios/tasks/docs/task_compatibility.test.ts`
- `package.json`
- `dist/typescript/projectkoios/tasks/docs/`
