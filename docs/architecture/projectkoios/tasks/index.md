<!-- Generated from specs/json/architecture/projectkoios/tasks/index.json. -->

# Subpackage projectkoios.tasks

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/index.json`](../../../../specs/json/architecture/projectkoios/tasks/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks`
- Architecture version: `0.4.0`
- Status: **Draft**
- Source SHA-256: `9a83cbb6c59a9152e0309a1409caf5b40b8296e8cf96268f690f43bdbf5d0d99`

## Current responsibility

The subpackage currently owns the configured authoritative Tasks document family: immutable combined DevelopmentTask records, explicit source-material, source-binding, decomposition, and dependency records, strict semantic validation, and deterministic Markdown rendering. Task records describe reviewed work structure without performing work, authorizing side effects, establishing readiness, or owning runtime persistence.

The concrete projectkoios.tasks.docs family currently validates and renders non-executable development-task records without inferring identifiers, decomposition, dependencies, priority, or execution order. This current ownership remains supported during the planned migration and does not mean the complete Task family transfer is already implemented.

The private @projectkoios/tasks TypeScript package remains a supported compatibility surface during transition. Its ./docs export is browser-safe, its ./docs/validator export is Node-only, and its narrow repository exports expose the current canonical repository records. No new independent Task, DevelopmentTask, ArchitectureTask, or ImplementationTask specialization semantics are added in TypeScript. Deterministically generated JavaScript and declarations remain committed so exact Git consumers do not execute dependency lifecycle scripts.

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

## Planned standalone incubation and mothership return

The exact incubation plan is `projectkoios.tasks.pi-agent-console-mvp#migrate-task-family-to-bootstrap` at `https://github.com/eragasa/projectkoios-bootstrap.git`, revision `145d12b4c6e1d4b7d3793e78ea9b77baee40cbe9`, authoritative path `specs/json/tasks/pi-agent-console-mvp.json`. Bootstrap temporarily incubates the complete Task-family vertical slice as the standalone `projectkoios-tasks` Python distribution. Its source package and stable consumer import namespace are `projectkoios.tasks`; consumers never import `projectkoios.bootstrap` for task semantics.

The incubation includes Task, DevelopmentTask, ArchitectureTask, ImplementationTask, source-material and source-binding records, decomposition and dependency records, task schemas, task-specific validators and renderers, shared fixtures, conformance tests, and migration evidence. The generic Task contract is derived from reviewed mothership compatibility evidence and implemented directly alongside its specializations. No temporary mothership generic Task API is introduced.

The standalone package must remain independent of Bootstrap runtime modules, FastAPI, Pi, browser, apartment, Git-mutation, and application-server behavior. General serialization, generic document foundations, and product and cross-repository architecture remain mothership-owned. Temporary package dependencies remain one-way and must not require consumers to import a second Task API.

After the standalone API and schema settle, a separately authorized cross-repository transfer returns the complete reviewed `projectkoios.tasks` source, tests, schemas, validators, renderers, fixtures, conformance coverage, and migration evidence to the mothership canonical Python source, test, and specification layout. The temporary `projectkoios-tasks` distribution is then retired. A permanent mothership `packages/tasks` subproject is not intended unless repository tooling strictly requires it.

## Compatibility and retirement gates

Current mothership Python and TypeScript Task surfaces remain supported compatibility authorities until the explicit versioned cutover. The cutover must ensure that no supported environment installs both the old mothership distribution and the temporary standalone distribution while both provide `projectkoios.tasks`. No new independent TypeScript specialization semantics are added.

Known first-party consumers migrate as implementation reaches them. An exhaustive provider or consumer inventory and per-owner attestation set are not prerequisites. Unknown external consumers are an accepted breaking-change risk addressed through versioning and migration documentation rather than a retirement stop condition.

Graduation and return require a stable API and schema, deterministic rendering and source migration, complete fixtures and conformance coverage, no Bootstrap runtime dependencies, accepted mothership architecture, no overlapping providers, and separate cross-repository transfer authorization. Incubation, stabilization, return, and retirement remain distinct reviewed steps; the planning revision does not itself change source, schemas, exports, imports, packages, or consumers.

## Navigation

- [Tasks documents](docs/index.md)
- [Parent package](../index.md)

## Source and test mapping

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
