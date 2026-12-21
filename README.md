# Project Koios

Project Koios is a local-first knowledge, modeling, and agentic workflow platform for scientific teaching and research.

It organizes notes, references, code, computational workflows, and generated artifacts using explicit schemas, provenance records, and reproducible transformations.

## Components

| Repository | Role |
|---|---|
| `projectkoios` | Product architecture and cross-repository decisions |
| `projectkoios-bootstrap` | Multi-repository operational coordination and Project Koios-specific Pi harness incubation |
| `projectkoios-agent` | Deferred reusable agent-domain components |
| `projectkoios-api` | HTTP API and runtime boundary |
| `projectkoios-applications` | Workflow/CPN-enabled cross-capability application composition |
| `projectkoios-courses` | Course modeling and authoring |
| `projectkoios-ingestion` | Source ingestion and document processing |
| `projectkoios-obsidian` | Obsidian integration and vault management |
| `projectkoios-references` | Reference and citation management |
| `projectkoios-research` | Research-portfolio identity and external-project relationships |
| `projectkoios-search` | Search and indexing |
| `projectkoios-simulations` | Neutral simulation abstractions and provider integrations |
| `projectkoios-web` | Browser interface |
| `projectkoios-workflow` | Generic workflow runtime, state, engine, and CPN contracts |

The operational repository map is maintained in
`projectkoios-bootstrap/maps/repositories.md`. The authoritative
[product architecture source](specs/json/architecture/_system/product/index.json)
generates the readable [product architecture](docs/architecture/_system/product/index.md).
The authoritative [Python policy source](specs/json/policy/python/code.json)
generates its [readable Markdown](docs/policy/python/code.md). The
[application architecture](docs/architecture.applications.md) defines the
shared `projectkoios.applications` owner and its reusable-component boundary.
`projectkoios.applications.pw_dft_scf` is a capability package under that owner,
not a standalone repository. The [adapter architecture](docs/architecture.adapters.md)
defines the documentation taxonomy, and the
[Frankenstein architecture](docs/architecture.frankenstein.md) records the
current bounded incubation and provenance disposition. Independently governed
scientific and pedagogical projects such as `physkit`, `msekit`,
`ksdft2effmass`, and `dacp2transport` retain their own ownership and authority.

## Product use cases

Cross-repository product outcomes are defined in the
[use-case catalog](docs/use-cases/README.md). Use cases state what users need to
accomplish without replacing architecture decisions, component contracts, or
project-specific research records.

The current independent use cases cover:

1. evidence-grounded textbook ingestion and RAG;
2. evidence-grounded manuscript and course-note development; and
3. evidence-grounded prospective research; and
4. evidence-grounded instrumented assurance from reviewed requirements through
   measurements, analysis, evidence-gated AI, and qualified human review.

Bounded cross-repository demonstrations are defined separately in the
[pilot catalog](docs/pilots/README.md). Pilot definitions do not authorize
execution or replace component contracts and private run evidence.

## TypeScript DataObject package

This repository owns the private `@projectkoios/tasks` package. TypeScript
source is rooted at `typescript/src`, with repository-owned TypeScript evidence
under `typescript/tests`. The package mirrors the bounded Python Tasks document
records and validation semantics and the semantic document DataObjects without
including rendering, semantic mapping codecs, schema generation, workflow
execution, Bootstrap transport, or publication behavior.

Consume it from the reviewed release tag or an exact owner commit rather than
an npm registry publication:

```bash
npm install "github:eragasa/projectkoios#v0.2.1"
# or pin an exact reviewed commit
npm install "github:eragasa/projectkoios#<full-commit-sha>"
```

The browser-safe DataObjects and Node-only validator use separate exports:

```typescript
import { SemanticDocument } from "@projectkoios/tasks/semantic";
import { TasksDocumentIndex } from "@projectkoios/tasks/docs";
import { TasksDocumentValidator } from "@projectkoios/tasks/docs/validator";
```

The `semantic` entry point contains runtime-frozen DataObjects and their closed
scalar vocabularies only. Python remains authoritative for semantic mapping
reconstruction and model-first JSON Schema generation.

The package also exposes `@projectkoios/tasks/schema` and maintained shared
fixtures under `@projectkoios/tasks/fixtures/*`.

## Python package layout

The Python distribution is rooted at `python/src`, with repository-owned Python
evidence under `python/test`. Model-first JSON Schema generation is imported from
`projectkoios.json_schema`; Python test filename validation is imported from
`projectkoios.validation`. Downstream exact-pin consumers must update the former
branch-only `projectkoios.schema` import when adopting this revision. No legacy
module alias is retained.

## Semantic documents

New document composition uses the presentation-neutral
`projectkoios.docs.semantic` algebra and the concrete
`projectkoios.docs.semantic.document.SemanticDocument` root. Semantic
records own represented structure only; Markdown, LaTeX, web, PDF, extraction,
layout, workflow, and publication effects remain outside the core model.
Canonical Task content is imported from `projectkoios.tasks.records`, so the
dependency is one-way from semantic documents to presentation-independent Task
records.

The former rendering-coupled `BaseDocument`, document components, and
`TasksDocumentIndex` remain compatibility surfaces for migration and are
explicitly deprecated. New consumers must not use those classes as semantic
model authority. Renderer implementations remain in this distribution under
`projectkoios.docs.renderers`. Existing renderer import paths remain deprecated
compatibility surfaces during migration and are not removed by this change.

## Repository console

The trusted-environment repository console edits repository-owned Tasks JSON
while showing the corresponding `SemanticTranscript` review. Unsaved text is
schema- and evidence-validated before preview. Save uses the SHA-256 observed
when the source was opened and updates both the authoritative JSON and its
configured generated Markdown.

Build the browser module and start the console for an explicit checkout:

```bash
npm run build
uv run projectkoios-repository-console --repository-root . --host 127.0.0.1 --port 8765
```

Open `http://127.0.0.1:8765/`. Host and port are operator-configurable; the
console introduces no login, token, remote repository discovery, database,
publication, release, or deployment behavior.

## Schema registry

Published and cross-repository JSON Schemas are discoverable through the
[mothership schema registry](schemas/README.md). The registry records canonical
URL-shaped identities and exact local content identities. Those URLs are not
claimed to resolve over HTTP until separately published, and validators resolve
schemas locally without implicit network access.

DataObject record schemas are generated from authoritative Python dataclasses,
type annotations, and field metadata. Regenerate or verify their exact bytes
with:

```bash
python3.14 -m tools.generate_data_object_schemas --write
python3.14 -m tools.generate_data_object_schemas --check
```

## Public presentation

The product-owned sources for public presentation are
[`public/project-catalog.json`](public/project-catalog.json) and
[`public/course-catalog.json`](public/course-catalog.json). The project catalog starts
with a bounded Project Koios overview and keeps available capabilities, development
work, and limitations distinct. The course catalog publishes safe identity and
migration-status metadata for identified courses while withholding all unreviewed
materials. Neither catalog is derived from private runtime state.

## Design commitments

- Local-first workflows
- Explicit provenance
- Scientific artifact semantics
- Obsidian-compatible Markdown
- Reproducible transformations
- Model-agnostic LLM harnesses
- Separation between pedagogy code and research code
