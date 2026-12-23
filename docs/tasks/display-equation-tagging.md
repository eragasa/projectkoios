<!-- Generated from specs/json/tasks/display-equation-tagging.json. -->

# Establish explicit tagged display-equation semantics

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/display-equation-tagging.json`](../../specs/json/tasks/display-equation-tagging.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/display-equation-tagging.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.display-equation-tagging`
- Document version: `0.2.1`
- Status: **Draft**
- Source SHA-256: `367b72280cdd1edb99bd35c873172fc94427695bcce7c9a46a1d48a74d31d919`

## Purpose

Record and sequence the Mothership-owned v2 evolution from the frozen SemanticDocument and SemanticTranscript v1 profiles to structured tagged display mathematics with explicit equation, align, or gather layout, row-level tag or suppression state, starred LaTeX rendering, and canonical Markdown preservation, while keeping v1 bytes exact and renderer, References, Notes, scientific-validation, and mutation authority separate.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.display-equation-tagging#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `semantic-architecture` | specs/json/architecture/projectkoios/docs/semantic/index.json | `a9c2e2c1f22c1bff8c9c471e2bd29fd826d9ae5150f437f1c946e82b63c6fee3` | 3503 |
| `display-math-architecture` | specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/index.json | `a8d802d8ada55a1f8c0c2fdb74e2adc75d28997f33f7546cbcb687b35016a1ca` | 3790 |
| `display-math-class-architecture` | specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/DisplayMath/index.json | `ebe7cb5e4ea70d89033751986a8926e85c28517a3175ea553809b1bbbc4f57fe` | 3916 |
| `python-display-math` | python/src/projectkoios/docs/semantic/blocks/display_math.py | `523e459da9c2a7a62705f88dd5411da97ee7fe7e6c7931fabf873f4d6bca4a84` | 3012 |
| `typescript-semantic-dataobjects` | typescript/src/projectkoios/docs/semantic/data_objects.ts | `9d7a62b37fbbc90f2add66089c2f034c685997df8e7207837f681fc5bad8f211` | 39928 |
| `semantic-document-schema` | specs/json/docs/semantic-document/schema/v1/schema.json | `c9c172e460d51c6990b5cd2ced88ae401b86897afede86c1cca95458a08166ff` | 22396 |
| `semantic-documents-task` | specs/json/tasks/semantic-documents.json | `cf15a96cdad52f613342fcd3f80521fe35b8b662880d6d76965b42944e27a3b1` | 14898 |
| `semantic-codec` | python/src/projectkoios/docs/semantic/codec.py | `e0259e6829446f58760c25e68c4f9e021d489f9130e286cbb2b93a67dbf306af` | 13044 |
| `semantic-document-root` | python/src/projectkoios/docs/semantic/document.py | `7d6a3f8e82ff008fc8ba3ba171363eabed70b0e646e1ac0964bb11a5d31e0b2f` | 5282 |
| `semantic-transcript-root` | python/src/projectkoios/docs/semantic/transcript.py | `d5827bc90d99b3241d86d069e4578807aaa84fe51901afa44570c2f4c38638ac` | 6851 |
| `semantic-section` | python/src/projectkoios/docs/semantic/blocks/sections/section.py | `a03123e8ebd4b50996151947afc4369d18a4e5a29d6f03524bc5b3e5b30ea65e` | 3745 |
| `semantic-proof` | python/src/projectkoios/docs/semantic/blocks/proof.py | `441f2ccd9cab16bc1a3a286fbf1de9334c894d883da39da52eb9b52019635ed2` | 2938 |
| `latex-renderer` | python/src/projectkoios/docs/renderers/latex.py | `c569bfd02cd08face625b21fe4019af6b06f8e7997abf4acd94c1a4dc655340d` | 22877 |
| `markdown-renderer` | python/src/projectkoios/docs/renderers/markdown.py | `c2ee8565fec7195943ee3a724309072f243fd64aefb059e2e913e6e4a9f4e08d` | 23083 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `99723e838be45de62cffd243c239699322fa3ecafd73c67cf3e1d13f4d2cc96b` | 28065 |

## Tasks

### `establish-display-equation-tagging` — Establish the tagged display-equation contract

Add a separately versioned semantic-document and semantic-transcript v2 family whose structured tagged display rows preserve explicit equation, align, or gather layout and prevent every unreviewed automatic number while leaving all v1 APIs, mappings, schemas, and canonical bytes unchanged.

- Value: `semantic-fidelity`
- Estimated size: `large`
- Requirements bindings: `semantic-architecture` (Mothership semantic ownership and current v1 compatibility boundary), `display-math-architecture` (Current display-math module responsibility and excluded inference), `semantic-codec` (Current exact typed reconstruction and canonical serialization boundary), `semantic-document-root` (Frozen SemanticDocument v1 profile and schema identity), `semantic-transcript-root` (Frozen SemanticTranscript v1 specialization and schema identity), `semantic-documents-task` (Existing semantic-document algebra and renderer separation)

#### Inputs

- The frozen v1 semantic-document and semantic-transcript roots, DisplayMath record, section and proof unions, Python codec, TypeScript DataObjects, generated schemas, and deterministic Markdown and LaTeX renderers.
- The reviewed requirement that tagged display equations retain explicit environment, row, visible-tag, label, and suppression state without inferred numbering or downstream domain conventions.
- The Python testing policy and existing semantic-document compatibility boundary.

#### Outputs

- A reviewed v2 tagged-display semantic family, explicit single-row migration boundary, deterministic starred LaTeX mapping, canonical Markdown fence, and validation evidence with unchanged v1 behavior.

#### Changes

- Keep SemanticDocument, SemanticTranscript, DisplayMath, their v1 profile and schema identities, public exports, reconstruction, and canonical serialization exact.
- Add SemanticDocumentV2 and SemanticTranscriptV2 roots plus version-matched DocumentSectionV2 and ProofV2 records so the v1 closed unions do not acquire successor records.
- Add TaggedDisplayMath, TaggedDisplayMathRow, DisplayMathEnvironment, and DisplayMathRowNumbering with explicit row-level tagged or suppressed state.
- Map equation, align, and gather semantics to equation*, align*, and gather* LaTeX environments and emit tag and label commands only from validated tagged rows.
- Preserve the exact TaggedDisplayMath canonical mapping in one projectkoios-display-math fenced Markdown JSON payload without interpreting expression text or creating a second codec.
- Offer only an explicit single-row v1 migration requiring caller-supplied equation environment and visible tag; do not parse or silently upgrade v1 expressions.
- Prove v1 compatibility, v2 validation, cross-language parity, reconstruction, schema behavior, migration failure boundaries, and independent rendering oracles.

#### Acceptance

- SemanticDocument v2 uses profile projectkoios.docs.semantic-document:v2 and schema specs/json/docs/semantic-document/schema/v2/schema.json; SemanticTranscript v2 uses the corresponding semantic-transcript:v2 identity and v2 schema path.
- TaggedDisplayMath rows represent every row as tagged or suppressed, and no rendered environment can generate an equation number absent from reviewed row state.
- The v2 Python and TypeScript surfaces expose the same discriminators, field bounds, correlated invariants, and closed unions without changing v1 classes or exports.
- LaTeX uses only starred equation-family environments plus explicit safe tags and labels; Markdown contains one canonical fenced mapping reconstructable through the existing semantic codec.
- Unchanged v1 mappings, schemas, canonical serialization, renderers, and public behavior remain exact; migration requires an explicit caller request and complete new tagged state.
- No source numbering, citekey qualification, scientific meaning, row structure, or missing semantic state is inferred.

#### Non-goals

- Define citekey.eq_id or any References-, Obsidian-, Notes-, course-, or domain-specific tag convention.
- Interpret LaTeX expressions, validate mathematical correctness, or accept scientific claims.
- Add HTML rendering, PDF extraction, workflow, persistence, publication, provider access, or external mutation authority.
- Claim that generic Markdown engines visually render the projectkoios-display-math fence without a Project Koios-aware consumer.
- Treat this task record as authorization to implement, open or merge a pull request, release, deploy, publish, or migrate consumer data.

### `decide-tagged-display-math-version-boundary` — Record the tagged DisplayMath v2 contract

Make the exact successor profile, wire, migration, row-numbering, LaTeX, and Markdown decision durable before changing semantic records or renderers.

- Value: `explicit-compatibility-boundary`
- Estimated size: `small`
- Requirements bindings: `display-math-class-architecture` (Current exact field contract, opaque expression, and environment/tag exclusion), `semantic-document-schema` (Frozen generated v1 wire shape), `semantic-codec` (Existing canonical mapping and JSON reconstruction boundary reused by the Markdown fence), `semantic-document-root` (Current v1 root profile and schema identity), `semantic-transcript-root` (Current v1 transcript specialization and schema identity), `semantic-section` (Current closed section union requiring a version-matched successor), `semantic-proof` (Current proof union requiring a version-matched successor), `typescript-semantic-dataobjects` (Current TypeScript v1 counterparts and exact-runtime-type unions), `latex-renderer` (Current equation renderer and safe identifier boundary), `markdown-renderer` (Current Markdown display-math rendering boundary)

#### Inputs

- The frozen DisplayMath, SemanticDocument, SemanticTranscript, DocumentSection, and Proof v1 mappings, schemas, Python and TypeScript public surfaces, canonical serialization behavior, and opaque-expression boundary.
- The requirement for equation, align, and gather with explicit row-level visible-tag or suppression state independent from downstream numbering conventions.
- The LaTeX rule that unstarred equation-family environments can generate numbers absent from semantic state.

#### Outputs

- A reviewed v2 contract with SemanticDocumentV2 and SemanticTranscriptV2 profiles, structured tagged rows, starred LaTeX mappings, canonical Markdown fencing, explicit single-row migration, and unchanged v1 behavior.

#### Changes

- Reserve projectkoios.docs.semantic-document:v2 and projectkoios.docs.semantic-transcript:v2 with schema IDs ending in semantic-document/schema/v2/schema.json and semantic-transcript/schema/v2/schema.json; root type discriminators remain semantic_document and semantic_transcript.
- Define SemanticDocumentV2, SemanticTranscriptV2, DocumentSectionV2, and ProofV2. Version-matched section and proof records retain document_section and proof discriminators but appear only in v2 profile-scoped annotations, leaving v1 unions unchanged.
- Define DisplayMathEnvironment wire values equation, align, and gather and DisplayMathRowNumbering wire values tagged and suppressed.
- Define TaggedDisplayMathRow with discriminator tagged_display_math_row and fields expression, numbering, visible_tag, and label. Expression is nonempty opaque text bounded at 262,144 characters. Visible tags and labels are at most 512 characters and must fully match the ASCII pattern [A-Za-z0-9][A-Za-z0-9_.:-]{0,511}.
- Require a tagged row to carry a nonempty visible_tag and optional label; require a suppressed row to carry null visible_tag and null label. No row state is inferred from expression text or position.
- Define TaggedDisplayMath with discriminator tagged_display_math and fields environment, rows, notation, math_profile_id, and source_references. Rows contain 1 through 4,096 exact TaggedDisplayMathRow values; math_profile_id remains bounded at 512 characters and source_references at 256 exact values.
- Require equation to contain exactly one tagged row. Require align and gather to contain at least one row and at least one tagged row; every remaining row is explicitly suppressed or independently tagged.
- Map equation, align, and gather to equation*, align*, and gather*. Emit each row expression unchanged, join align or gather rows structurally, and emit tag plus optional label only for tagged rows. Starred environments make suppressed rows unnumbered without parsing expressions.
- Render Markdown as the exact UTF-8 concatenation of an opening triple-backtick fence with info string projectkoios-display-math and newline, the complete TaggedDisplayMath.to_json() bytes decoded as UTF-8 without stripping, compacting, reindenting, or otherwise rewriting their multiline canonical form and trailing newline, and a closing triple-backtick fence with newline. Reconstruction encodes the complete bytes between the fence lines as UTF-8 and passes them unchanged to TaggedDisplayMath.from_json(); no Markdown-local codec is introduced.
- Define an explicit single-row migration action that accepts one v1 DisplayMath plus caller-supplied equation environment and safe visible tag, retains the exact expression, notation, math_profile_id, optional label, and source_references, and returns one tagged v2 row. Reject align, gather, missing tags, inferred rows, and repository-wide automatic migration.

#### Acceptance

- The decision fixes the exact v2 profile and schema identities, public record names, discriminators, field names, bounds, reconstruction rules, and correlated invariants while freezing every v1 identity and shape.
- The row contract represents tagged and suppressed numbering explicitly, associates labels only with tagged rows, and rejects unsafe tag or label tokens before rendering.
- The starred LaTeX mapping emits no number absent from reviewed row state and does not parse, normalize, split, or rewrite opaque expressions.
- The projectkoios-display-math fence contains the complete existing multiline canonical JSON bytes, including their trailing newline, and reconstructs the exact TaggedDisplayMath value without claiming generic Markdown visual rendering.
- Single-row migration preserves exact v1 state plus caller-supplied equation tag and fails closed for every multi-row or inferred migration request.
- Generic visible-tag semantics remain independent from downstream citekey or source-number policy.

#### Non-goals

- Implement the selected records, schemas, renderers, or migration action in this decision slice.
- Parse or rewrite opaque LaTeX expressions to discover rows or suppress numbering.
- Remove or mutate the current v1 profiles, schemas, public exports, or renderer behavior.
- Make the custom Markdown fence visually render in generic Markdown engines.
- Choose downstream HTML or Notes presentation conventions.

### `implement-tagged-display-math-records` — Implement the v2 tagged display-math family

Implement the reviewed v2 semantic-document and semantic-transcript family, structured tagged rows, explicit migration boundary, schemas, exports, and architecture without modifying v1 behavior.

- Value: `versioned-tagged-dataobjects`
- Estimated size: `large`
- Requirements bindings: `python-display-math` (Frozen Python v1 display-math implementation surface), `semantic-codec` (Existing canonical codec extended rather than duplicated), `semantic-document-root` (Frozen v1 document root and model-first schema boundary), `semantic-transcript-root` (Frozen v1 transcript root requiring a version-matched successor), `semantic-section` (Closed section union requiring a v2 counterpart), `semantic-proof` (Closed proof union requiring a v2 counterpart), `typescript-semantic-dataobjects` (Runtime-frozen TypeScript counterpart surface), `semantic-document-schema` (Exact v1 schema regression boundary)

#### Inputs

- A reviewed v2 contract with SemanticDocumentV2 and SemanticTranscriptV2 profiles, structured tagged rows, starred LaTeX mappings, canonical Markdown fencing, explicit single-row migration, and unchanged v1 behavior.

#### Outputs

- Python and TypeScript v2 semantic roots and tagged-display records with deterministic reconstruction, canonical serialization, generated v2 schemas, exports, migration, and current architecture documentation.

#### Changes

- Add DisplayMathEnvironment, DisplayMathRowNumbering, TaggedDisplayMathRow, and TaggedDisplayMath with the exact reviewed wire values, bounds, safe-token pattern, and correlated row invariants.
- Add DocumentSectionV2 and ProofV2 closed unions reusing unchanged compatible v1 blocks while admitting only TaggedDisplayMath instead of v1 DisplayMath in the successor display-math positions.
- Add SemanticDocumentV2 and SemanticTranscriptV2 roots with the exact v2 profile and schema identities while retaining root discriminators, document identity and section invariants, transcript provenance and completeness invariants, and all v1 classes unchanged.
- Add runtime-frozen TypeScript counterparts, v2 closed unions, exact constructor validation, and public semantic exports without adding a TypeScript mapping codec.
- Extend the existing Python semantic codec only as required by the new exact annotations; retain one canonical mapping and JSON boundary.
- Generate and register semantic-document and semantic-transcript v2 schemas without changing v1 schema bytes or catalog identities.
- Add the explicit single-row v1-to-v2 migration action and reject align, gather, missing tags, inferred rows, and bulk automatic migration.
- Update parent-first semantic, block, versioned-root, section, proof, schema, migration, and compatibility architecture in the same implementation vertical slice.

#### Acceptance

- Python and TypeScript constructors reject unknown environments, unsafe tags or labels, incomplete numbering state, invalid row associations, wrong exact types, and profile-incompatible blocks.
- Tagged v2 values round trip exactly through public Python mapping and JSON APIs while TypeScript represents the same frozen state and invariants.
- Generated v2 schemas accept representative document and transcript values and reject missing, unknown, malformed, or v1-mixed state; runtime validation retains the exact transcript source identity, ordered provenance, completeness, and limitations invariants.
- The single-row migration preserves exact v1 expression, notation, math profile, label, and source references plus the caller-supplied safe tag and rejects every unsupported request.
- Current v1 classes, exports, mappings, schemas, canonical bytes, and tests remain unchanged and covered by explicit regression evidence.

#### Non-goals

- Render Markdown, LaTeX, HTML, PDF, or Notes output in the record layer.
- Infer rows, environments, tags, labels, or suppression state during migration.
- Create a second semantic package, schema generator, or TypeScript mapping codec.
- Replace v1 public names with v2 aliases or force downstream migration.

### `render-tagged-display-mathematics` — Render v2 tagged display mathematics deterministically

Consume the reviewed v2 tagged rows in Mothership Markdown and LaTeX renderers without inventing, omitting, parsing, or renumbering equation information.

- Value: `deterministic-tag-preservation`
- Estimated size: `medium`
- Requirements bindings: `semantic-documents-task` (Renderer placement and presentation-consumer boundary), `display-math-class-architecture` (Distinct expression, environment, tag, label, and no-inference responsibilities), `semantic-codec` (Canonical JSON boundary reused in the Markdown fence), `latex-renderer` (Current deterministic equation rendering and safe identifier behavior), `markdown-renderer` (Current deterministic Markdown display-math behavior and v1 regression surface)

#### Inputs

- A reviewed v2 contract with SemanticDocumentV2 and SemanticTranscriptV2 profiles, structured tagged rows, starred LaTeX mappings, canonical Markdown fencing, explicit single-row migration, and unchanged v1 behavior.
- Python and TypeScript v2 semantic roots and tagged-display records with deterministic reconstruction, canonical serialization, generated v2 schemas, exports, migration, and current architecture documentation.

#### Outputs

- Deterministic v2 Markdown and LaTeX rendering that preserves exact structured row state without automatic numbering or a second serialization codec.

#### Changes

- Map equation, align, and gather to equation*, align*, and gather* respectively.
- Emit each row expression unchanged. For align and gather, join reviewed rows structurally with LaTeX row separators rather than parsing expression text.
- Append tag and optional label commands only to tagged rows; append neither to suppressed rows. Reuse the reviewed safe-token validation and fail closed on invalid state.
- Render Markdown as the exact projectkoios-display-math fence containing the complete multiline canonical TaggedDisplayMath.to_json() bytes, including their trailing newline, without compaction or reformatting.
- Reconstruct the fenced payload through TaggedDisplayMath.from_json in focused contract evidence without adding a Markdown-local parser for semantic fields.
- Keep all v1 Markdown and LaTeX bytes unchanged.

#### Acceptance

- Independent LaTeX oracles contain exact starred environment commands, structural row separators, unchanged expression bytes, explicit tags and labels for tagged rows, and no numbering commands for suppressed rows.
- Single-row equation and single- or multi-row align and gather cases contain no automatic number absent from reviewed semantic state.
- Independent Markdown oracles contain exactly the reviewed fence lines and canonical JSON payload, and the payload reconstructs the identical TaggedDisplayMath value.
- Malformed, incomplete, contradictory, or unsafe row state fails before rendering.
- Existing v1 renderer bytes remain exact, and renderers acquire no extraction, scientific-validation, numbering-policy, persistence, publication, or external-mutation authority.

#### Non-goals

- Add References HTML rendering or Obsidian Notes projection.
- Choose or alter the semantic row model or presentation grammar during implementation.
- Parse or rewrite opaque LaTeX expressions to discover rows or suppress numbering.
- Claim generic Markdown visual rendering for the custom fence.
- Publish documents, mutate external files, or scientifically validate mathematical expressions.

### `verify-tagged-display-equation-contract` — Verify the tagged display-equation contract

Provide independent, proportionate evidence for version compatibility, semantic validation, cross-language parity, schema behavior, and deterministic rendering.

- Value: `independent-contract-evidence`
- Estimated size: `medium`
- Requirements bindings: `python-testing-policy` (Independent-oracle, artifact, regression, and evidence-category requirements), `semantic-document-schema` (Current exact v1 schema regression artifact), `semantic-codec` (Canonical mapping and JSON reconstruction evidence boundary), `latex-renderer` (Current v1 LaTeX bytes and successor rendering surface), `markdown-renderer` (Current v1 Markdown bytes and successor fenced-payload surface)

#### Inputs

- Python and TypeScript v2 semantic roots and tagged-display records with deterministic reconstruction, canonical serialization, generated v2 schemas, exports, migration, and current architecture documentation.
- Deterministic v2 Markdown and LaTeX rendering that preserves exact structured row state without automatic numbering or a second serialization codec.

#### Outputs

- Focused fixtures, independent Python and TypeScript assertions, generated-artifact checks, architecture validation, and full regression evidence for tagged display equations.

#### Changes

- Add exact one-row equation and single- and multi-row align and gather fixtures covering independently tagged rows, explicitly suppressed rows, optional labels, opaque expressions, profiles, and source references.
- Add malformed environment, wrong equation row count, all-suppressed displays, empty or unsafe tag and label tokens, contradictory numbering state, invalid row types, unknown fields, v1-v2 mixing, automatic-number leakage, and unsupported migration evidence.
- Add exact projectkoios-display-math fence and canonical JSON payload fixtures plus reconstruction evidence through the existing codec.
- Add explicit single-row migration success and missing-tag, non-equation, inferred-row, and bulk-migration rejection cases.
- Assert Python and TypeScript represented-state parity without using one implementation as the other's oracle.
- Assert exact v1 mapping and canonical-byte regression separately from tagged-profile evidence.
- Run model-first schema checks, document rendering checks, architecture topology validation, maintained linters, type checks, and relevant full test suites.

#### Acceptance

- Evidence distinguishes structural validation, deterministic rendering conformance, v1 compatibility, and scientific correctness; scientific correctness is explicitly not evaluated.
- Independent expected values prove v2 profile identity, environment, row numbering, visible tags, labels, expression content, math profile, and source references round trip without conflation.
- Independent renderer bytes prove starred LaTeX mapping and canonical Markdown fencing without using renderer output as the semantic-record oracle.
- Exact v1 fixtures prove unchanged mappings, schemas, exports, canonical bytes, and renderer output separately from v2 evidence.
- Changed architecture and task Markdown exactly match their authoritative JSON sources.
- The complete relevant Python and TypeScript validation baseline passes without weakening existing checks.

#### Non-goals

- Use renderer output as the sole semantic-record oracle.
- Claim that passing tests validate mathematics or downstream Notes behavior.
- Require live providers, network services, production documents, or external vault mutation.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `establish-display-equation-tagging` | `decide-tagged-display-math-version-boundary` | Defines the explicit successor wire, row-numbering, LaTeX, Markdown, migration, and v1 compatibility contract before implementation. |
| `establish-display-equation-tagging` | `implement-tagged-display-math-records` | Implements the reviewed versioned semantic state across Python, TypeScript, reconstruction, schemas, exports, and architecture. |
| `establish-display-equation-tagging` | `render-tagged-display-mathematics` | Preserves explicit environment, row, tag, and suppression state in deterministic Mothership presentations without automatic numbering. |
| `establish-display-equation-tagging` | `verify-tagged-display-equation-contract` | Provides independent compatibility, validation, rendering, artifact, and regression evidence. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `decide-tagged-display-math-version-boundary` | A reviewed v2 contract with SemanticDocumentV2 and SemanticTranscriptV2 profiles, structured tagged rows, starred LaTeX mappings, canonical Markdown fencing, explicit single-row migration, and unchanged v1 behavior. | `implement-tagged-display-math-records` | A reviewed v2 contract with SemanticDocumentV2 and SemanticTranscriptV2 profiles, structured tagged rows, starred LaTeX mappings, canonical Markdown fencing, explicit single-row migration, and unchanged v1 behavior. | Semantic records, schemas, exports, and migration cannot change until the exact v2 compatibility and representation boundary is reviewed. |
| `decide-tagged-display-math-version-boundary` | A reviewed v2 contract with SemanticDocumentV2 and SemanticTranscriptV2 profiles, structured tagged rows, starred LaTeX mappings, canonical Markdown fencing, explicit single-row migration, and unchanged v1 behavior. | `render-tagged-display-mathematics` | A reviewed v2 contract with SemanticDocumentV2 and SemanticTranscriptV2 profiles, structured tagged rows, starred LaTeX mappings, canonical Markdown fencing, explicit single-row migration, and unchanged v1 behavior. | Renderer implementation must consume already reviewed starred LaTeX and canonical Markdown contracts rather than choosing presentation semantics in code. |
| `implement-tagged-display-math-records` | Python and TypeScript v2 semantic roots and tagged-display records with deterministic reconstruction, canonical serialization, generated v2 schemas, exports, migration, and current architecture documentation. | `render-tagged-display-mathematics` | Python and TypeScript v2 semantic roots and tagged-display records with deterministic reconstruction, canonical serialization, generated v2 schemas, exports, migration, and current architecture documentation. | Renderers must consume reviewed v2 semantic state rather than inventing environment, row, tag, label, or suppression semantics. |
| `implement-tagged-display-math-records` | Python and TypeScript v2 semantic roots and tagged-display records with deterministic reconstruction, canonical serialization, generated v2 schemas, exports, migration, and current architecture documentation. | `verify-tagged-display-equation-contract` | Python and TypeScript v2 semantic roots and tagged-display records with deterministic reconstruction, canonical serialization, generated v2 schemas, exports, migration, and current architecture documentation. | Semantic, schema, reconstruction, cross-language, migration, and v1 regression evidence require the reviewed implementation. |
| `render-tagged-display-mathematics` | Deterministic v2 Markdown and LaTeX rendering that preserves exact structured row state without automatic numbering or a second serialization codec. | `verify-tagged-display-equation-contract` | Deterministic v2 Markdown and LaTeX rendering that preserves exact structured row state without automatic numbering or a second serialization codec. | Independent rendering oracles require completed starred LaTeX and canonical Markdown behavior with unchanged v1 bytes. |
