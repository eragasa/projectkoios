<!-- Generated from specs/json/tasks/display-equation-tagging.json. -->

# Establish explicit tagged display-equation semantics

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/display-equation-tagging.json`](../../specs/json/tasks/display-equation-tagging.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/display-equation-tagging.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.display-equation-tagging`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `a823861447f7e70475d0659fc5e93927d87da28f6f663cb4531ed56cfcdb23be`

## Purpose

Define the Mothership-owned evolution from the current DisplayMath shape in the SemanticDocument v1 profile to reviewed display mathematics with an explicit equation, align, or gather environment and a required visible tag, while retaining exact v1 mapping and canonical-serialization behavior through an explicit version boundary and keeping renderer, References, Notes, scientific-validation, and mutation authority separate.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.display-equation-tagging#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `semantic-architecture` | specs/json/architecture/projectkoios/docs/semantic/index.json | `ae3214a685a4ffefcdbdcd078448d1a9066ef6d1e48062c2670c186de71b7752` | 3348 |
| `display-math-architecture` | specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/index.json | `e613e1929bdb4b1d38a357661d85747f4b6878e1a40213b091239aa4d41bd0bf` | 3392 |
| `display-math-class-architecture` | specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/DisplayMath/index.json | `ebe7cb5e4ea70d89033751986a8926e85c28517a3175ea553809b1bbbc4f57fe` | 3916 |
| `python-display-math` | python/src/projectkoios/docs/semantic/blocks/display_math.py | `523e459da9c2a7a62705f88dd5411da97ee7fe7e6c7931fabf873f4d6bca4a84` | 3012 |
| `typescript-semantic-dataobjects` | typescript/src/projectkoios/docs/semantic/data_objects.ts | `53312adeee5c0d04ffbd4ac45c7111302cbc6626771864933f9898c4dd144b45` | 26914 |
| `semantic-document-schema` | specs/json/docs/semantic-document/schema/v1/schema.json | `c9c172e460d51c6990b5cd2ced88ae401b86897afede86c1cca95458a08166ff` | 22396 |
| `semantic-documents-task` | specs/json/tasks/semantic-documents.json | `a09af28e1478480fb56a07469cf912a665ab17e36663ace1039c7d8fa7f8e95c` | 14898 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `99723e838be45de62cffd243c239699322fa3ecafd73c67cf3e1d13f4d2cc96b` | 28065 |

## Tasks

### `establish-display-equation-tagging` — Establish the tagged display-equation contract

Evolve Mothership-owned semantic display mathematics so every new reviewed tagged value carries an explicit equation, align, or gather environment and a required nonempty visible tag independent from its optional semantic label.

- Value: `semantic-fidelity`
- Estimated size: `medium`
- Requirements bindings: `semantic-architecture` (Mothership semantic ownership and current v1 compatibility boundary), `display-math-architecture` (Current display-math module responsibility and excluded inference), `semantic-documents-task` (Existing semantic-document algebra and renderer separation)

#### Inputs

- The current DisplayMath architecture, Python record, TypeScript DataObject, SemanticDocument v1 schema, canonical reconstruction, and deterministic Markdown and LaTeX renderers.
- The reviewed requirement that new tagged display equations retain an explicit environment and visible tag without inferred numbering or downstream domain conventions.
- The Python testing policy and existing semantic-document compatibility boundary.

#### Outputs

- A reviewed tagged display-equation semantic contract, explicit version boundary, deterministic renderer behavior, and validation evidence that preserve unchanged v1 mappings exactly.

#### Changes

- Define a closed display-environment vocabulary containing equation, align, and gather.
- Represent one required nonempty visible tag separately from the optional semantic cross-reference label.
- Choose and document an explicit version boundary that preserves unchanged v1 mapping and canonical-serialization bytes and rejects missing environment or tag state for new tagged values.
- Implement the reviewed Python and TypeScript semantic records, reconstruction, generated schemas, exports, and architecture in one later vertical slice.
- Render the exact reviewed environment and tag deterministically in LaTeX and preserve equivalent reviewed state in deterministic Markdown.
- Prove current v1 compatibility, new tagged-state validation, cross-language parity, reconstruction, schema behavior, and independent rendering oracles.

#### Acceptance

- New reviewed tagged display values cannot be constructed or rendered without an explicit equation, align, or gather environment and a nonempty visible tag.
- Environment, visible tag, optional label, opaque expression, math profile, and source references remain independent represented values.
- Unchanged v1 mappings and canonical serialization remain exact; migration into the tagged contract occurs only through a reviewed explicit version boundary.
- Python, TypeScript, JSON Schema, mapping reconstruction, canonical serialization, Markdown, and LaTeX agree on the reviewed tagged contract.
- No source numbering, citekey qualification, scientific meaning, or missing semantic state is inferred.

#### Non-goals

- Define citekey.eq_id or any References-, Obsidian-, Notes-, course-, or domain-specific tag convention.
- Interpret LaTeX expressions, validate mathematical correctness, or accept scientific claims.
- Add HTML rendering, PDF extraction, workflow, persistence, publication, provider access, or external mutation authority.
- Treat this task record as authorization to implement, open or merge a pull request, release, deploy, publish, or migrate consumer data.

### `decide-tagged-display-math-version-boundary` — Decide the tagged DisplayMath version boundary

Define the exact successor wire and migration contract before changing semantic records or renderers.

- Value: `explicit-compatibility-boundary`
- Estimated size: `small`
- Requirements bindings: `display-math-class-architecture` (Current exact field contract and environment/tag exclusion), `semantic-document-schema` (Current generated v1 wire shape), `python-display-math` (Authoritative Python v1 record), `typescript-semantic-dataobjects` (Current TypeScript v1 counterpart)

#### Inputs

- The current DisplayMath mapping and discriminator within the SemanticDocument v1 profile, generated schema, Python and TypeScript public surfaces, and canonical serialization behavior.
- The requirement for equation, align, and gather plus one explicit nonempty visible tag independent from label.

#### Outputs

- A reviewed version-boundary decision specifying tagged record shape, profile identity, migration behavior, v1 preservation, and invalid-state handling.

#### Changes

- Compare a successor semantic-document profile, a successor record discriminator, and any compatibility-preserving representation against exact reconstruction and serialization constraints.
- Select one explicit version mechanism without adding silent defaults or treating optional v1 state as a valid tagged value.
- Specify closed environment wire values equation, align, and gather; required visible-tag bounds; independent optional label behavior; and decoder and encoder obligations.
- Specify how existing v1 values remain readable and byte-stable and how an explicitly requested migration fails when required environment or visible-tag state is absent.

#### Acceptance

- The decision names the exact profile identity, discriminator behavior, schema identity, field names, bounds, and reconstruction rules for tagged values.
- The decision proves that unchanged v1 mappings are neither rewritten nor silently upgraded.
- The decision rejects environment or visible-tag inference from label, expression, source order, source references, or collection position.
- The decision separates generic visible-tag semantics from downstream citekey or source-number policy.

#### Non-goals

- Implement the selected record, schema, renderer, or migration.
- Remove the current v1 profile or require immediate downstream migration.
- Choose downstream HTML or Notes presentation conventions.

### `implement-tagged-display-math-records` — Implement tagged display-math records

Implement the selected versioned tagged-display semantic contract across authoritative Python, TypeScript counterparts, reconstruction, schema artifacts, exports, and architecture.

- Value: `versioned-tagged-dataobjects`
- Estimated size: `medium`
- Requirements bindings: `python-display-math` (Authoritative Python semantic-record implementation surface), `typescript-semantic-dataobjects` (Runtime-frozen TypeScript counterpart surface), `semantic-document-schema` (Generated schema and exact v1 regression boundary)

#### Inputs

- A reviewed version-boundary decision specifying tagged record shape, profile identity, migration behavior, v1 preservation, and invalid-state handling.

#### Outputs

- Versioned Python and TypeScript tagged display-math values with deterministic reconstruction, canonical serialization, generated schemas, exports, and current architecture documentation.

#### Changes

- Add the closed environment vocabulary and required nonempty visible-tag state according to the reviewed version decision.
- Retain opaque expression, notation, math profile, optional label, and source references as independent fields with explicit bounds and exact types.
- Update SemanticDocument unions, public mapping reconstruction, canonical serialization, TypeScript runtime-frozen counterparts, exports, and model-first schema generation.
- Update parent-first semantic, block, module, class, schema, and compatibility architecture in the same implementation vertical slice.
- Add an explicit migration action only if the reviewed decision requires one; fail closed when required tagged state is unavailable.

#### Acceptance

- Python and TypeScript constructors reject unknown environments, empty tags, wrong exact types, and correlated invalid state.
- Tagged values round trip exactly through public mapping and JSON APIs while retaining environment, tag, label, expression, profile, and source references independently.
- Generated schemas accept representative tagged values and reject missing, unknown, or malformed state.
- Current v1 values and canonical bytes remain unchanged and covered by regression evidence.

#### Non-goals

- Render Markdown, LaTeX, HTML, PDF, or Notes output in the record layer.
- Infer missing environment or visible-tag state during migration.
- Create a second semantic package, schema generator, or TypeScript mapping codec.

### `render-tagged-display-mathematics` — Render tagged display mathematics deterministically

Consume the reviewed tagged semantic state in Mothership Markdown and LaTeX renderers without inventing or renumbering equation information.

- Value: `deterministic-tag-preservation`
- Estimated size: `medium`
- Requirements bindings: `semantic-documents-task` (Renderer placement and presentation-consumer boundary), `display-math-class-architecture` (Distinct expression, environment, tag, and label responsibilities)

#### Inputs

- Versioned Python and TypeScript tagged display-math values with deterministic reconstruction, canonical serialization, generated schemas, exports, and current architecture documentation.

#### Outputs

- Deterministic Markdown and LaTeX rendering that preserves the selected environment, visible tag, optional label, and opaque expression independently.

#### Changes

- Emit the exact selected equation, align, or gather begin and end environment in LaTeX.
- Emit one explicit tag command containing the reviewed visible tag and retain an optional safe label independently.
- Define and document a deterministic Markdown representation that preserves environment and visible-tag state for downstream consumers instead of reducing tagged values to untagged display delimiters.
- Escape or reject presentation-control values according to existing renderer safety boundaries while retaining the opaque mathematical expression contract.
- Keep legacy v1 rendering behavior unchanged.

#### Acceptance

- Independent LaTeX oracles contain the exact selected begin and end environment, explicit tag command, optional label behavior, and expression bytes.
- Independent Markdown oracles retain the same reviewed environment and visible tag without generated numbering.
- Equation, align, and gather cases are each covered, including tag and label distinction and malformed-state rejection.
- Renderers consume semantic state and acquire no extraction, scientific-validation, numbering-policy, persistence, publication, or external-mutation authority.

#### Non-goals

- Add References HTML rendering or Obsidian Notes projection.
- Compile LaTeX, publish documents, or mutate external files.
- Interpret, normalize, or scientifically validate opaque expressions.

### `verify-tagged-display-equation-contract` — Verify the tagged display-equation contract

Provide independent, proportionate evidence for version compatibility, semantic validation, cross-language parity, schema behavior, and deterministic rendering.

- Value: `independent-contract-evidence`
- Estimated size: `medium`
- Requirements bindings: `python-testing-policy` (Independent-oracle, artifact, regression, and evidence-category requirements), `semantic-document-schema` (Current exact v1 schema regression artifact)

#### Inputs

- Versioned Python and TypeScript tagged display-math values with deterministic reconstruction, canonical serialization, generated schemas, exports, and current architecture documentation.
- Deterministic Markdown and LaTeX rendering that preserves the selected environment, visible tag, optional label, and opaque expression independently.

#### Outputs

- Focused fixtures, independent Python and TypeScript assertions, generated-artifact checks, architecture validation, and full regression evidence for tagged display equations.

#### Changes

- Add exact equation, align, and gather fixtures with distinct visible tags and optional labels.
- Add malformed environment, empty tag, missing tagged state, unknown field, unsafe label, and unsupported migration evidence.
- Assert Python and TypeScript represented-state parity without using one implementation as the other's oracle.
- Assert exact v1 mapping and canonical-byte regression separately from tagged-profile evidence.
- Run model-first schema checks, document rendering checks, architecture topology validation, maintained linters, type checks, and relevant full test suites.

#### Acceptance

- Evidence distinguishes structural validation, deterministic rendering conformance, v1 compatibility, and scientific correctness; scientific correctness is explicitly not evaluated.
- Independent expected values prove environment, visible tag, optional label, expression, math profile, and source references round trip without conflation.
- Changed architecture and task Markdown exactly match their authoritative JSON sources.
- The complete relevant Python and TypeScript validation baseline passes without weakening existing checks.

#### Non-goals

- Use renderer output as the sole semantic-record oracle.
- Claim that passing tests validate mathematics or downstream Notes behavior.
- Require live providers, network services, production documents, or external vault mutation.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `establish-display-equation-tagging` | `decide-tagged-display-math-version-boundary` | Defines the explicit successor contract and preserves exact v1 compatibility before implementation. |
| `establish-display-equation-tagging` | `implement-tagged-display-math-records` | Implements the reviewed versioned semantic state across Python, TypeScript, reconstruction, schemas, exports, and architecture. |
| `establish-display-equation-tagging` | `render-tagged-display-mathematics` | Preserves explicit environment and visible-tag state in deterministic Mothership presentations. |
| `establish-display-equation-tagging` | `verify-tagged-display-equation-contract` | Provides independent compatibility, validation, rendering, artifact, and regression evidence. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `decide-tagged-display-math-version-boundary` | A reviewed version-boundary decision specifying tagged record shape, profile identity, migration behavior, v1 preservation, and invalid-state handling. | `implement-tagged-display-math-records` | A reviewed version-boundary decision specifying tagged record shape, profile identity, migration behavior, v1 preservation, and invalid-state handling. | Semantic records and schemas cannot change until the exact compatibility and migration boundary is reviewed. |
| `implement-tagged-display-math-records` | Versioned Python and TypeScript tagged display-math values with deterministic reconstruction, canonical serialization, generated schemas, exports, and current architecture documentation. | `render-tagged-display-mathematics` | Versioned Python and TypeScript tagged display-math values with deterministic reconstruction, canonical serialization, generated schemas, exports, and current architecture documentation. | Renderers must consume reviewed semantic state rather than inventing environment or visible-tag semantics. |
| `implement-tagged-display-math-records` | Versioned Python and TypeScript tagged display-math values with deterministic reconstruction, canonical serialization, generated schemas, exports, and current architecture documentation. | `verify-tagged-display-equation-contract` | Versioned Python and TypeScript tagged display-math values with deterministic reconstruction, canonical serialization, generated schemas, exports, and current architecture documentation. | Semantic, schema, reconstruction, cross-language, and v1 regression evidence require the reviewed implementation. |
| `render-tagged-display-mathematics` | Deterministic Markdown and LaTeX rendering that preserves the selected environment, visible tag, optional label, and opaque expression independently. | `verify-tagged-display-equation-contract` | Deterministic Markdown and LaTeX rendering that preserves the selected environment, visible tag, optional label, and opaque expression independently. | Independent rendering oracles require completed deterministic presentation behavior. |
