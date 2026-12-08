<!-- Generated from specs/json/architecture/projectkoios/policy/docs/validator/index.json. -->

# Module projectkoios.policy.docs.validator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/validator/index.json`](../../../../../../specs/json/architecture/projectkoios/policy/docs/validator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/validator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `e3f23d48e31470d6f9a9707e3e22d6254ce4092752f897d375eeb4fa07d5166c`

## Current responsibility

The module owns strict loading and validation of one authoritative structured-policy JSON source before rendering.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| ValidatedPolicyDocument | Correlates one reconstructed PolicyDocumentIndex with its exact authoritative source bytes. |
| PolicyDocumentValidator | Validates safe input shape, the pinned schema, semantic reconstruction, and declared source identity. |

## Navigation

- ValidatedPolicyDocument
- PolicyDocumentValidator
- Parent package: projectkoios.policy.docs

## Source mapping

- python/src/projectkoios/policy/docs/validator.py
