<!-- Generated from specs/json/architecture/projectkoios/policy/docs/validator/ValidatedPolicyDocument/index.json. -->

# Class ValidatedPolicyDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/validator/ValidatedPolicyDocument/index.json`](../../../../../../../specs/json/architecture/projectkoios/policy/docs/validator/ValidatedPolicyDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/validator/ValidatedPolicyDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.validator.validated-policy-document`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `fcd5a7fd65607629e2e9e68b62bc121ca884c0cd944d1a38fb415e69901cc120`

## Current responsibility

`ValidatedPolicyDocument` is a frozen, slotted correlation record that encapsulates one reconstructed `PolicyDocumentIndex` or resolved `PolicyDocumentCollection`, the exact authoritative root source bytes that produced it, and the configuration-derived rendering context.

## Invariants

- `document` is the semantically reconstructed policy leaf or recursive collection.
- `source_bytes` are the exact selected source bytes validated before reconstruction.
- The record duplicates no leaf or collection fields and owns no filesystem effects, policy acceptance, release, or publication authority.

## Test evidence

- tests/projectkoios/policy/docs/test__PolicyDocumentValidator.py covers construction through the strict validator boundary.

## Source mapping

- src/python/projectkoios/policy/docs/validator.py
