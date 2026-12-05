<!-- Generated from specs/json/architecture/projectkoios/tasks/index.json. -->

# Subpackage projectkoios.tasks

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/index.json`](../../../../specs/json/architecture/projectkoios/tasks/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `a4bbc40a326ef943a95b5558da062506a7eab6f25ca4f4a2a5ba75791d8bf579`

## Current responsibility

The subpackage owns the configured authoritative Tasks document family: immutable development-task records, explicit decomposition and dependency assertions, strict semantic validation, and deterministic Markdown rendering. Task records describe reviewed work structure without performing work, authorizing side effects, establishing readiness, or owning runtime persistence.

The concrete projectkoios.tasks.docs family validates and renders non-executable development-task records without inferring identifiers, decomposition, dependencies, priority, or execution order. Coordination and future execution semantics remain outside this package.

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
