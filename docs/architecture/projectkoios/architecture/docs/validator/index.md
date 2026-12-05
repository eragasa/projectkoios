<!-- Generated from specs/json/architecture/projectkoios/architecture/docs/validator/index.json. -->

# Module projectkoios.architecture.docs.validator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/docs/validator/index.json`](../../../../../../specs/json/architecture/projectkoios/architecture/docs/validator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/docs/validator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture.docs.validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `b170aa679b67eb2558e978e0ddc36a4ed529b74c42cda18e64468c027c0399c8`

## Current responsibility

The module owns the Architecture-family adapter around shared configuration and strict JSON validation. It rejects non-Architecture families, derives one rendering context, and returns validated mapping values with exact authoritative bytes.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `ValidatedArchitectureDocument` | Correlated Architecture mapping, exact source bytes, and rendering context. |
| `ArchitectureDocumentValidator` | Validate one configured Architecture source through the pinned local schema. |

## Navigation

- [`ValidatedArchitectureDocument`](ValidatedArchitectureDocument/index.md)
- [`ArchitectureDocumentValidator`](ArchitectureDocumentValidator/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/architecture/docs/validator.py`
