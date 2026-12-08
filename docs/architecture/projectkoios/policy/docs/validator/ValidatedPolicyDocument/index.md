<!-- Generated from specs/json/architecture/projectkoios/policy/docs/validator/ValidatedPolicyDocument/index.json. -->

# Class ValidatedPolicyDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/validator/ValidatedPolicyDocument/index.json`](../../../../../../../specs/json/architecture/projectkoios/policy/docs/validator/ValidatedPolicyDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/validator/ValidatedPolicyDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.validator.validated-policy-document`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `1aaa1516fc1fc2fad721c43d0641ada0c73272d07c88ec018efc9a31897dfc4b`

## Current responsibility

`ValidatedPolicyDocument` is a frozen, slotted correlation record that encapsulates one reconstructed `PolicyDocumentIndex` or resolved `PolicyDocumentCollection`, the exact authoritative root source bytes that produced it, and the configuration-derived rendering context.

## Invariants

- `document` is the semantically reconstructed policy leaf or recursive collection.
- `source_bytes` are the exact selected source bytes validated before reconstruction.
- The record duplicates no leaf or collection fields and owns no filesystem effects, policy acceptance, release, or publication authority.

## Test evidence

- python/test/projectkoios/policy/docs/test__PolicyDocumentValidator.py covers construction through the strict validator boundary.

## Source mapping

- python/src/projectkoios/policy/docs/validator.py
