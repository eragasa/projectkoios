<!-- Generated from specs/json/architecture/projectkoios/docs/validator/ValidatedJsonDocument/index.json. -->

# Class ValidatedJsonDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/validator/ValidatedJsonDocument/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/validator/ValidatedJsonDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/validator/ValidatedJsonDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.validator.validated-json-document`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `4b95d0cbdfdb223d4f09412bd97a78d08bc22f37236796945dff26c767ce53ce`

## Current contract

`ValidatedJsonDocument` is a frozen, slotted result correlating one schema-validated JSON object with the exact authoritative bytes used for parsing and validation. It performs no family-specific semantic reconstruction.

## Evidence

- `python/test/projectkoios/docs/test__JsonDocumentValidator.py` verifies exact source-byte retention and parsed object identity.
- Family validators preserve this correlation while constructing Architecture, Policy, or Tasks results.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/validator.py`
