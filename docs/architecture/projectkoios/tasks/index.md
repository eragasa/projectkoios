<!-- Generated from specs/json/architecture/projectkoios/tasks/index.json. -->

# Subpackage projectkoios.tasks

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/index.json`](../../../../specs/json/architecture/projectkoios/tasks/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks`
- Architecture version: `0.8.0`
- Status: **Draft**
- Source SHA-256: `5bb57ba7ebe1022336405e593c87c3d32e475aaed20f7ac735048ad62aed7e2b`

## Current responsibility

The mothership directly and permanently owns the complete `projectkoios.tasks` vertical slice. The current implementation provides the configured authoritative Tasks document family: immutable combined DevelopmentTask records, explicit source-material, source-binding, decomposition, and dependency records, strict semantic validation, and deterministic Markdown rendering.

The canonical Python family now exports Task, DevelopmentTask, ArchitectureTask, and ImplementationTask. Task owns only semantic identity, title, objective, inputs, outputs, acceptance, and non-goals. DevelopmentTask adds its current development planning and provenance fields; ArchitectureTask and ImplementationTask are zero-additional-field DevelopmentTask specializations.

Completion occurs in the existing mothership source, test, specification, fixture, and generated-document layout. It adds the generic Task contract and the DevelopmentTask, ArchitectureTask, and ImplementationTask specializations without creating another distribution, copied authority, or parallel provider.

The private @projectkoios/tasks TypeScript package remains a supported compatibility surface while API and schema changes are versioned. Its ./docs export is browser-safe, its ./docs/validator export is Node-only, and deterministically generated JavaScript and declarations remain committed so exact Git consumers do not execute dependency lifecycle scripts.

## Ownership boundary

```text
authoritative Tasks JSON
  -> TasksDocumentIndex.from_json()
  -> immutable task, source, and edge records
  -> derived TasksDocumentSection tree
  -> semantic Markdown and LaTeX
  -> TasksDocumentValidator
  -> TasksDocumentRenderer provenance
  -> deterministic generated Markdown
  -/> execution
  -/> side-effect authorization
  -/> scheduling or dispatch
  -/> CPN runtime semantics
```

## Direct mothership completion

The Bootstrap coordination source is `projectkoios.tasks.pi-agent-console-mvp#integrate-mothership-task-family` at `https://github.com/eragasa/projectkoios-bootstrap.git`, revision `34d5f54f61f9b09e973e93a6304c3bb52f8bb2fb`, authoritative path `specs/json/tasks/pi-agent-console-mvp.json`. That pinned revision still requires migration behavior and must receive a separately authorized no-migration plan correction before integration. Bootstrap continues to own FastAPI task-management, Pi harness, and application-adapter behavior only; it pins and consumes a reviewed mothership revision and does not copy Task semantics, schemas, validators, renderers, fixtures, or provider code.

The mothership implements Task, DevelopmentTask, ArchitectureTask, ImplementationTask, source and graph records, task schemas, validators, renderers, fixtures, and conformance tests directly under the existing canonical Python source, test, specification, and fixture layout. Authoritative Task documents remain on the existing schema and combined DevelopmentTask wire shape; no Task-family schema or document migration is planned. No standalone `projectkoios-tasks` distribution or permanent `packages/tasks` subproject is created.

The generic Task record remains YAGNI-bounded to identity, objective, inputs, outputs, acceptance, and non-goals. Source provenance remains a document or specialization concern and is not part of the generic Task contract until a demonstrated use case requires it.

General serialization, generic document foundations, product architecture, and the complete Task-family implementation remain mothership-owned. Services and application adapters consume the canonical `projectkoios.tasks` API without importing task semantics from Bootstrap.

## Compatibility and integration

Current mothership Python and TypeScript Task surfaces remain compatibility authorities while the generic and specialized Python classes retain the existing combined DevelopmentTask wire contract. No schema or authoritative Task-document migration is planned. No second distribution or provider is created, so supported environments continue to obtain `projectkoios.tasks` from the mothership.

Known first-party consumers pin a reviewed exact mothership revision and adapt only their application boundaries when required. An exhaustive consumer inventory and owner-attestation gate are not required. Unknown external consumers continue under the current compatibility baseline unless a separately authorized future contract change is reviewed.

Completion requires stable API and schema contracts, deterministic rendering, complete fixtures and conformance coverage, preserved canonical imports and serialization for unchanged mappings, and exact Bootstrap integration against a reviewed mothership revision. Task-family completion does not require schema or authoritative document migration.

## Navigation

- [Generic Task foundation](base/index.md)
- [Task specializations](specializations/index.md)
- [Tasks documents](docs/index.md)
- [Parent package](../index.md)

## Source and test mapping

- `tests/projectkoios/tasks/specializations/test__TaskSpecializations.py`
- `src/python/projectkoios/tasks/specializations.py`
- `tests/projectkoios/tasks/base/test__Task.py`
- `src/python/projectkoios/tasks/base.py`
- `src/python/projectkoios/tasks/docs/`
- `tests/projectkoios/tasks/docs/`
- `specs/json/tasks/`
- `src/typescript/projectkoios/tasks/docs/`
- `tests/typescript/projectkoios/tasks/docs/`
- `fixtures/tasks/`
- `package.json`
- `package-lock.json`
- `.node-version`
- `tsconfig.typescript.base.json`
- `tsconfig.typescript.build.json`
- `tsconfig.typescript.json`
- `eslint.config.js`
- `vitest.config.ts`
- `dist/typescript/projectkoios/tasks/docs/`
- `src/typescript/projectkoios/repository/base.ts`
- `src/typescript/projectkoios/repository/worktree.ts`
- `tests/typescript/projectkoios/repository/base.test.ts`
- `tests/typescript/projectkoios/repository/worktree.test.ts`
- `dist/typescript/projectkoios/repository/base.js`
- `dist/typescript/projectkoios/repository/base.d.ts`
- `dist/typescript/projectkoios/repository/worktree.js`
- `dist/typescript/projectkoios/repository/worktree.d.ts`
