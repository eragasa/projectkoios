<!-- Generated from specs/json/architecture/projectkoios/architecture/index.json. -->

# Subpackage projectkoios.architecture

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/index.json`](../../../../specs/json/architecture/projectkoios/architecture/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `e6a01091a3223df7f1c8fdee13a96bb22b0a5e29a23d2a00fff184eac2826079`

## Current responsibility

The subpackage owns family-specific tooling for validating authoritative Architecture JSON sources and producing deterministic one-way Markdown mirrors. It composes shared family configuration, strict JSON validation, code blocks, and Mermaid diagrams without accepting architecture or parsing command-line arguments.

## Dependency flow

```mermaid
flowchart TD
    CLI[DocumentRenderingCommand] --> AV[ArchitectureDocumentValidator]
    AV --> JV[JsonDocumentValidator]
    JV --> SRC[Authoritative Architecture JSON]
    JV --> SCHEMA[Architecture schema]
    AV --> VAD[ValidatedArchitectureDocument]
    VAD --> AR[ArchitectureDocumentRenderer]
    AR --> CB[CodeBlock]
    AR --> MD[MermaidDiagram]
    AR --> OUT[Generated Architecture Markdown]
```

## Navigation

- [Architecture documents](docs/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/architecture/__init__.py`
- `python/src/projectkoios/architecture/docs/`
