<!-- Generated from specs/json/architecture/projectkoios/tasks/index.json. -->

# Subpackage projectkoios.tasks

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/index.json`](../../../../specs/json/architecture/projectkoios/tasks/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `32b716c5462c5efcd91b8101267178b291ea6af2df8bc140596566dff19b223f`

## Current responsibility

The subpackage owns the configured authoritative Tasks document family: immutable development-task records, explicit decomposition and dependency assertions, strict semantic validation, and deterministic Markdown rendering. Task records describe reviewed work structure without performing work, authorizing side effects, establishing readiness, or owning runtime persistence.

The concrete projectkoios.tasks.docs family validates and renders non-executable development-task records without inferring identifiers, decomposition, dependencies, priority, or execution order. Coordination and future execution semantics remain outside this package.

The private @projectkoios/tasks TypeScript package source-mirrors the bounded task record and validator modules. Its ./docs export is browser-safe, its ./docs/validator export is Node-only, and neither export includes rendering, workflow, Bootstrap transport, release, or publication behavior. Deterministically generated JavaScript and declarations are committed as non-authoritative derived files so exact Git-commit consumers do not execute dependency lifecycle scripts.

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
