<!-- Generated from specs/json/architecture/projectkoios/docs/validator/ValidatedJsonDocument/index.json. -->

# Class ValidatedJsonDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/validator/ValidatedJsonDocument/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/validator/ValidatedJsonDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/validator/ValidatedJsonDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.validator.validated-json-document`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `3c0eb3e4d4cc2f2086b41356aabfc6ece02a81e0687222cadb49b18f955f0193`

## Current contract

`ValidatedJsonDocument` is a frozen, slotted result correlating one schema-validated JSON object with the exact authoritative bytes used for parsing and validation. It performs no family-specific semantic reconstruction.

## Evidence

- `tests/projectkoios/docs/test__JsonDocumentValidator.py` verifies exact source-byte retention and parsed object identity.
- Family validators preserve this correlation while constructing Architecture, Policy, or Tasks results.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/validator.py`
