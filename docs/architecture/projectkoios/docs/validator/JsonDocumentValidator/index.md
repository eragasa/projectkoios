<!-- Generated from specs/json/architecture/projectkoios/docs/validator/JsonDocumentValidator/index.json. -->

# Class JsonDocumentValidator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/validator/JsonDocumentValidator/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/validator/JsonDocumentValidator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/validator/JsonDocumentValidator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.validator.json-document-validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `f019099dc1bfb12973ef2939e53e4855e8d74600e20de1c8e246a58427cb94c9`

## Current contract

`JsonDocumentValidator` validates one bounded regular non-symlinked JSON source against one bounded regular non-symlinked pinned local schema. Both inputs are limited to `MAX_INPUT_BYTES`. Parsing rejects duplicate object members, `NaN`, `Infinity`, `-Infinity`, and non-object roots.

Validation checks the schema itself with the Draft 2020-12 metaschema, validates the source object, and returns exact source bytes with parsed values. The action does not infer document family semantics or rewrite source data.

## Evidence

- `python/test/projectkoios/docs/test__JsonDocumentValidator.py` covers exact bytes, duplicate members, non-object roots, nonfinite constants, symlinks, the byte limit, invalid schemas, and nonconforming sources.
- Architecture, Policy, and Tasks validator tests cover family-specific composition.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/validator.py`
