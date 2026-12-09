<!-- Generated from specs/json/tasks/semantic-documents.json. -->

# Establish the presentation-neutral semantic document algebra

> **GENERATED MARKDOWN.**
> [`specs/json/tasks/semantic-documents.json`](../../specs/json/tasks/semantic-documents.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Tasks --source specs/json/tasks/semantic-documents.json --write`; do not edit it independently.

- Task document ID: `projectkoios.tasks.semantic-documents`
- Document version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `8c34014325bf82b6e5d4ce50afeb6f6bf24111ae8ec0e746bf4a7c636c89e311`

## Purpose

Replace rendering-coupled projectkoios.docs model authority with one Mothership-owned, immutable, presentation-neutral SemanticDocument algebra that reuses canonical Task records and model-first JSON Schema generation while retaining explicitly deprecated compatibility surfaces for bounded migration.

## Identity and graph semantics

Task IDs are stable human-readable slugs scoped to this document. The complete reference is `projectkoios.tasks.semantic-documents#<task_id>`. Array order does not imply priority, execution order, or dependency.

Decomposition states contribution to a composite outcome. Dependencies are separate direct output-to-input assertions. Neither relation authorizes execution.

## Requirements sources

| Source ID | Repository path | SHA-256 | Bytes |
| --- | --- | --- | --- |
| `docs-architecture` | specs/json/architecture/projectkoios/docs/index.json | `9c309d3492b541ec83285e7122888ce392a2657ce8a03603d1251ff54b930c9b` | 5608 |
| `task-records-architecture` | specs/json/architecture/projectkoios/tasks/records/index.json | `6fb0fc3cb370598bc7b25affb8fd536bf6773a20ca2983671a28e4e68eca64e7` | 2558 |
| `dataobject-schema-generation` | specs/json/tasks/dataobject-schema-generation.json | `f50032471dfff13f6f55c708c5bad8f9018d1f4686390c675298d43e907b35bc` | 10145 |
| `python-code-policy` | specs/json/policy/python/code.json | `e30698a44dac1593cff843e2fcd56657f23f9a815a8453a27f15293d1f792e84` | 99087 |
| `python-testing-policy` | specs/json/policy/python/testing.json | `99723e838be45de62cffd243c239699322fa3ecafd73c67cf3e1d13f4d2cc96b` | 28065 |

## Tasks

### `establish-semantic-document-algebra` — Establish the semantic document algebra

Provide one immutable renderer-neutral SemanticDocument root and a closed set of semantic component records under projectkoios.docs.base and projectkoios.docs.semantic.

- Value: `renderer-neutral-document-authority`
- Estimated size: `large`
- Requirements bindings: `docs-architecture` (Semantic ownership and compatibility boundary), `python-code-policy` (Python model and ownership policy)

#### Inputs

- Reviewed docs architecture, Python policy, and bounded static prototype evidence.

#### Outputs

- A Mothership-owned semantic document algebra with exact public reconstruction, runtime-frozen TypeScript DataObject counterparts, and no rendering effects.

#### Changes

- Add thin BaseRecord and BaseSemanticDocument classifications.
- Add semantic text, source-reference, citation, opaque math, proof, bibliography, block, list, table, diagram, recursive section, and complete-document records.
- Use explicit wire discriminators and ordinary JSON arrays for immutable tuple state.
- Add a private-package TypeScript semantic export containing only runtime-frozen DataObject counterparts and supporting closed scalar vocabularies.

#### Acceptance

- SemanticDocument round trips through public from_mapping(), from_dict(), from_json(), to_dict(), and to_json() without private tuple tags.
- Core semantic records expose no Markdown, LaTeX, web, PDF, extraction, workflow, or publication effects.
- InlineMath and DisplayMath retain opaque expression text plus explicit notation and do not interpret LaTeX.
- TypeScript semantic DataObjects preserve the reviewed fields, discriminators, immutable arrays, closed unions, and correlated invariants while exposing no renderer or mapping-codec entry point.

#### Non-goals

- Own CandidateBibliography, candidate status, ResearchReport, transcript layout, extraction, or BibLaTeX rendering.
- Own presentation rendering inside the semantic record algebra; renderers remain a separate docs.renderers layer.
- Create a parallel documentation package instead of replacing projectkoios.docs authority.
- Add TypeScript renderers, semantic mapping codecs, schema generation, extraction, layout, workflow, persistence, or publication behavior.

### `separate-task-record-authority` — Separate canonical Task records from legacy Task documents

Make projectkoios.tasks.records independent of docs so semantic documents may compose canonical Tasks through a one-way dependency.

- Value: `one-way-task-document-dependency`
- Estimated size: `medium`
- Requirements bindings: `task-records-architecture` (Canonical Task record ownership), `python-code-policy` (One-way dependency and semantic module naming)

#### Inputs

- Current canonical Task records and reviewed Task ownership architecture.

#### Outputs

- A presentation-independent canonical Task record module and deprecated legacy import aliases.

#### Changes

- Move Python Task source, development-task, decomposition-edge, and dependency-edge authority to projectkoios.tasks.records.
- Update canonical Mothership imports to use the records module.
- Retain projectkoios.tasks.docs.index aliases and rendering documents only as deprecated compatibility surfaces.

#### Acceptance

- projectkoios.tasks.records imports no projectkoios.docs module.
- Semantic DocumentSection may round trip canonical Task records without a duplicate docs-owned Task model.
- Legacy Task record import locations resolve to the canonical class identities during migration.

#### Non-goals

- Add execution routes, scheduling, workflow semantics, or authorization to Task records.
- Remove legacy TasksDocumentIndex in the same compatibility release.
- Create another Task distribution.

### `generate-semantic-document-schema` — Generate the SemanticDocument schema artifact

Register and deterministically check Draft 2020-12 SemanticDocument and SemanticTranscript schemas generated from authoritative dataclasses, annotations, and field metadata.

- Value: `semantic-document-schema-authority`
- Estimated size: `medium`
- Requirements bindings: `dataobject-schema-generation` (Shared deterministic model-first schema contract), `python-testing-policy` (Independent schema and artifact evidence)

#### Inputs

- A reviewed SemanticDocument model and the shared DataObject schema generator.

#### Outputs

- Versioned semantic-document and semantic-transcript schema artifacts, catalog records, and drift checks.

#### Changes

- Add SemanticDocument to the shared DataObject schema-generation command.
- Generate versioned semantic-document and semantic-transcript schema artifacts under specs/json/docs.
- Register exact schema identity, hash, byte count, and Documentation ownership in the local catalog.

#### Acceptance

- Draft202012Validator accepts representative serialized SemanticDocument values and rejects unknown fields.
- Repeated model-first generation produces exact identical bytes.
- No docs-local schema generator or parallel schema authority is introduced.

#### Non-goals

- Claim that JSON Schema proves correlated semantic invariants.
- Publish schema URLs over HTTP.
- Replace canonical Task schemas.

### `establish-semantic-document-renderers` — Establish semantic document renderers

Keep deterministic presentation implementations in this distribution under projectkoios.docs.renderers while ensuring they consume rather than own SemanticDocument values.

- Value: `in-distribution-semantic-renderers`
- Estimated size: `medium`
- Requirements bindings: `docs-architecture` (Renderer placement and semantic ownership boundary), `python-testing-policy` (Independent deterministic rendering evidence)

#### Inputs

- A reviewed renderer-neutral SemanticDocument algebra.

#### Outputs

- Deterministic Markdown and LaTeX renderers under projectkoios.docs.renderers.

#### Changes

- Add a typed document-renderer boundary and closed renderer target enum.
- Adapt the bounded Markdown renderer to canonical semantic records and Task records.
- Add deterministic LaTeX rendering without introducing BibLaTeX, extraction, layout, persistence, or publication authority.

#### Acceptance

- Renderers accept SemanticDocument values and do not mutate or reconstruct semantic source state.
- Representative Markdown and LaTeX bytes are asserted independently and remain deterministic.
- Legacy renderer paths remain available as deprecated compatibility surfaces and are not removed.

#### Non-goals

- Interpret semantic records as extraction, workflow, acceptance, or publication instructions.
- Add web, PDF, BibLaTeX, or candidate-bibliography rendering in this change.
- Move renderer implementations to another distribution.

### `deprecate-legacy-document-surfaces` — Deprecate legacy rendering-coupled document surfaces

Preserve bounded migration compatibility while making SemanticDocument the authority for new document composition.

- Value: `reviewable-document-migration`
- Estimated size: `medium`
- Requirements bindings: `docs-architecture` (Replacement and compatibility policy), `python-testing-policy` (Regression and independent-oracle evidence)

#### Inputs

- The semantic document replacement and the existing document-family compatibility APIs.

#### Outputs

- Explicit runtime and architecture deprecation markers, migration guidance, and regression evidence.

#### Changes

- Add runtime or architecture deprecation markers to legacy BaseDocument, sections, components, and Tasks document classes where practical.
- Document canonical replacement imports and the retained compatibility boundary.
- Retain existing legacy tests while adding focused independent-oracle SemanticDocument tests.

#### Acceptance

- Legacy compatibility classes expose inspectable deprecation metadata without changing represented legacy data or flooding owner-internal rendering paths with warnings.
- Architecture documentation labels legacy rendering-coupled surfaces as deprecated rather than semantic authority.
- New semantic tests do not use legacy renderers as an oracle.

#### Non-goals

- Remove all compatibility imports immediately.
- Silently mutate legacy document values into SemanticDocument values.
- Remove legacy renderer implementations or move renderers out of this distribution.

## Decomposition

| Parent task | Child task | Contribution |
| --- | --- | --- |
| `establish-semantic-document-algebra` | `separate-task-record-authority` | Provides the one-way canonical Task composition boundary. |
| `establish-semantic-document-algebra` | `generate-semantic-document-schema` | Provides the generated versioned wire contract and drift evidence. |
| `establish-semantic-document-algebra` | `establish-semantic-document-renderers` | Provides deterministic presentations without transferring semantic ownership to renderers. |
| `establish-semantic-document-algebra` | `deprecate-legacy-document-surfaces` | Provides the bounded migration from rendering-coupled compatibility APIs. |

## Dependencies

| Prerequisite task | Required output | Dependent task | Consumed input | Rationale |
| --- | --- | --- | --- | --- |
| `separate-task-record-authority` | A presentation-independent canonical Task record module and deprecated legacy import aliases. | `establish-semantic-document-algebra` | Reviewed docs architecture, Python policy, and bounded static prototype evidence. | The semantic algebra must compose canonical Task records without introducing a docs-to-legacy-docs cycle. |
| `establish-semantic-document-algebra` | A Mothership-owned semantic document algebra with exact public reconstruction, runtime-frozen TypeScript DataObject counterparts, and no rendering effects. | `generate-semantic-document-schema` | A reviewed SemanticDocument model and the shared DataObject schema generator. | The generated artifact follows the reviewed authoritative dataclass model. |
| `establish-semantic-document-algebra` | A Mothership-owned semantic document algebra with exact public reconstruction, runtime-frozen TypeScript DataObject counterparts, and no rendering effects. | `establish-semantic-document-renderers` | A reviewed renderer-neutral SemanticDocument algebra. | Presentation implementations consume the reviewed semantic root without owning composition. |
| `establish-semantic-document-algebra` | A Mothership-owned semantic document algebra with exact public reconstruction, runtime-frozen TypeScript DataObject counterparts, and no rendering effects. | `deprecate-legacy-document-surfaces` | The semantic document replacement and the existing document-family compatibility APIs. | Compatibility surfaces can be deprecated only after the canonical replacement exists. |
