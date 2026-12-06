<!-- Generated from specs/json/architecture/projectkoios/tasks/index.json. -->

# Subpackage projectkoios.tasks

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/index.json`](../../../../specs/json/architecture/projectkoios/tasks/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `b1588a2b639383e9faee429cb0fdb6b7a2df72ec3ba0691bbad1cbc999d8a690`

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

## Planned complete Task-family transfer

The exact replacement plan is `projectkoios.tasks.pi-agent-console-mvp#migrate-task-family-to-bootstrap` at `https://github.com/eragasa/projectkoios-bootstrap.git`, revision `f8a0f126b20c9154fd57b500ac8309c9ede41d45`, authoritative path `specs/json/tasks/pi-agent-console-mvp.json`. It plans transfer of the complete Task-family vertical slice to one harness-independent Bootstrap-owned Python package so consumers do not coordinate imports from two task APIs.

The transfer includes Task, DevelopmentTask, ArchitectureTask, ImplementationTask, source-material and source-binding records, decomposition and dependency records, task schemas, task-specific validators and renderers, shared fixtures, and the migration contract. The generic Task contract is derived from reviewed mothership compatibility evidence and implemented directly in the same Bootstrap-owned package as its specializations. No new mothership generic Task source or public export is introduced during transition.

Project Koios continues to own general serialization, generic document models, generic document validation and rendering foundations, and product and cross-repository architecture authority. Bootstrap task-domain code must remain independent of FastAPI, Pi, browser, apartment, Git-mutation, and application-runtime modules even though those application behaviors are also owned by Bootstrap.

## Compatibility and retirement gates

Current mothership Python and TypeScript task surfaces, schemas, fixtures, declarations, package exports, and exact consumers remain supported until a reviewed schema revision, shared parity fixtures, deterministic source migration, one-way dependency proof, and consumer-by-consumer migration are complete. The transition adds no new independent TypeScript specialization semantics.

The current specialization plan remains Draft during coordination. It may become Superseded only after structured external replacement references are supported by the task schema, models, validators, and renderers; the exact Bootstrap replacement is published; every known consumer is migrated or has an accepted compatibility treatment; and legacy retirement is separately reviewed and authorized. A planned transfer or passing parity test does not itself authorize source removal, export changes, package publication, or consumer migration.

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
