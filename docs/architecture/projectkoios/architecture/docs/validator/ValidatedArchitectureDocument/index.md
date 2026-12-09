<!-- Generated from specs/json/architecture/projectkoios/architecture/docs/validator/ValidatedArchitectureDocument/index.json. -->

# Class ValidatedArchitectureDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/docs/validator/ValidatedArchitectureDocument/index.json`](../../../../../../../specs/json/architecture/projectkoios/architecture/docs/validator/ValidatedArchitectureDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/docs/validator/ValidatedArchitectureDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture.docs.validator.validated-architecture-document`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `bce51ac21fadc375f616e2d92fe6f99c774c35119c9d78cfe626437617343c2e`

## Current contract

`ValidatedArchitectureDocument` is a frozen, slotted result correlating one reconstructed `ArchitectureDocumentIndex`, the exact authoritative source bytes used for validation and hashing, and the configuration-derived `DocumentRenderingContext`. The semantic document owns reconstructed fields while the result owns exact source evidence and routing; the result performs no filesystem effects.

## Evidence

- `python/test/projectkoios/architecture/docs/test__ArchitectureDocumentValidator.py` verifies exact source-byte retention, Architecture identity, and derived output context.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/architecture/docs/validator.py`
