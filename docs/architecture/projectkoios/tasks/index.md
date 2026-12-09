<!-- Generated from specs/json/architecture/projectkoios/tasks/index.json. -->

# Subpackage projectkoios.tasks

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/index.json`](../../../../specs/json/architecture/projectkoios/tasks/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks`
- Architecture version: `0.7.0`
- Status: **Draft**
- Source SHA-256: `0bed81564b7ba15b29cabaf14da5e3922355d35a2895b39685b427dba50554b7`

## Current responsibility

The mothership directly and permanently owns the complete `projectkoios.tasks` vertical slice. `projectkoios.tasks.records` is the presentation-independent Python authority for immutable DevelopmentTask, source-material, source-binding, decomposition, and dependency records. Legacy Tasks document validation and rendering remain deprecated compatibility behavior under `projectkoios.tasks.docs`.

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

The exact Bootstrap integration plan is `projectkoios.tasks.pi-agent-console-mvp#integrate-mothership-task-family` at `https://github.com/eragasa/projectkoios-bootstrap.git`, revision `34d5f54f61f9b09e973e93a6304c3bb52f8bb2fb`, authoritative path `specs/json/tasks/pi-agent-console-mvp.json`. Bootstrap owns FastAPI task-management, Pi harness, and application-adapter behavior only. It pins and consumes a reviewed mothership revision and does not copy Task semantics, schemas, validators, renderers, fixtures, or provider code.

The mothership implements Task, DevelopmentTask, ArchitectureTask, ImplementationTask, source and graph records, task schemas, validators, renderers, fixtures, conformance tests, and deterministic migration directly under the existing canonical Python source, test, specification, and fixture layout. No standalone `projectkoios-tasks` distribution or permanent `packages/tasks` subproject is created.

The generic Task record remains YAGNI-bounded to identity, objective, inputs, outputs, acceptance, and non-goals. Source provenance remains a document or specialization concern and is not part of the generic Task contract until a demonstrated use case requires it.

General serialization, generic document foundations, product architecture, and the complete Task-family implementation remain mothership-owned. Services and application adapters consume the canonical `projectkoios.tasks` API without importing task semantics from Bootstrap.

## Compatibility and migration

Current mothership Python and TypeScript Task surfaces remain compatibility authorities while generic and specialized contracts, schemas, and migrations are introduced through explicit versions. No second distribution or provider is created, so supported environments continue to obtain `projectkoios.tasks` from the mothership.

Known first-party consumers migrate as implementation reaches them. An exhaustive consumer inventory and owner-attestation gate are not required. Unknown external consumers are an accepted breaking-change risk addressed by versioned contracts and migration documentation.

Completion requires stable API and schema contracts, deterministic rendering and document migration, complete fixtures and conformance coverage, preserved canonical imports, and exact Bootstrap integration against a reviewed mothership revision. The planning revision does not itself change source, schemas, exports, imports, fixtures, packages, or consumers.

## Navigation

- [Generic Task foundation](base/index.md)
- [Task specializations](specializations/index.md)
- [Canonical Task records](records/index.md)
- [Deprecated Tasks documents](docs/index.md)
- [Parent package](../index.md)

## Source and test mapping

- `python/test/projectkoios/tasks/specializations/test__TaskSpecializations.py`
- `python/src/projectkoios/tasks/specializations.py`
- `python/test/projectkoios/tasks/base/test__Task.py`
- `python/src/projectkoios/tasks/base.py`
- `python/src/projectkoios/tasks/records.py`
- `python/src/projectkoios/tasks/docs/`
- `python/test/projectkoios/tasks/docs/`
- `specs/json/tasks/`
- `typescript/src/projectkoios/tasks/docs/`
- `typescript/tests/projectkoios/tasks/docs/`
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
- `typescript/src/projectkoios/repository/base.ts`
- `typescript/src/projectkoios/repository/worktree.ts`
- `typescript/tests/projectkoios/repository/base.test.ts`
- `typescript/tests/projectkoios/repository/worktree.test.ts`
- `dist/typescript/projectkoios/repository/base.js`
- `dist/typescript/projectkoios/repository/base.d.ts`
- `dist/typescript/projectkoios/repository/worktree.js`
- `dist/typescript/projectkoios/repository/worktree.d.ts`
