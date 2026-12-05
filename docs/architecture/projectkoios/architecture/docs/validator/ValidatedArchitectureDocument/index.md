<!-- Generated from specs/json/architecture/projectkoios/architecture/docs/validator/ValidatedArchitectureDocument/index.json. -->

# Class ValidatedArchitectureDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/docs/validator/ValidatedArchitectureDocument/index.json`](../../../../../../../specs/json/architecture/projectkoios/architecture/docs/validator/ValidatedArchitectureDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/docs/validator/ValidatedArchitectureDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture.docs.validator.validated-architecture-document`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `3fe212b4250c195ff6453d42fbbe69d1458719af2cdb50caf7cf0ceb38abfc57`

## Current contract

`ValidatedArchitectureDocument` is a frozen, slotted result correlating one reconstructed `ArchitectureDocumentIndex`, the exact authoritative source bytes used for validation and hashing, and the configuration-derived `DocumentRenderingContext`. The semantic document owns reconstructed fields while the result owns exact source evidence and routing; the result performs no filesystem effects.

## Evidence

- `tests/projectkoios/architecture/docs/test__ArchitectureDocumentValidator.py` verifies exact source-byte retention, Architecture identity, and derived output context.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/architecture/docs/validator.py`
