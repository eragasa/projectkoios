<!-- Generated from specs/json/architecture/projectkoios/policy/docs/validator/PolicyDocumentValidator/index.json. -->

# Class PolicyDocumentValidator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/validator/PolicyDocumentValidator/index.json`](../../../../../../../specs/json/architecture/projectkoios/policy/docs/validator/PolicyDocumentValidator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/validator/PolicyDocumentValidator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.validator.policy-document-validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `6fe82e476bf3ac7b7308cdcaafc1b4946e6fe4ad5fa7c8c2cb04294bcb601cd8`

## Current responsibility

`PolicyDocumentValidator` consumes the configured Policy family, validates one selected authoritative JSON source, and reconstructs either one `PolicyDocumentIndex` leaf or the explicit recursive `PolicyDocumentCollection` root.

## Validation boundary

- Inputs are regular non-symlinked files within the configured byte bound.
- Duplicate JSON members, non-standard numeric constants, and non-object roots fail closed.
- The local pinned Draft 2020-12 schema is checked before source validation.
- The source satisfies the shared leaf-or-collection schema and semantic reconstruction.
- Collection references remain under the Policy source root and cannot select the schema or root collection.
- Every referenced leaf is independently strict-parsed, schema-validated, and reconstructed as `PolicyDocumentIndex`.
- Duplicate source references, collection IDs, policy IDs, and invalid branch/leaf mixtures fail closed.
- The `all_policies` root references every configured Policy leaf exactly once; omitted or orphaned sources fail closed.
- The declared source path identifies the selected input exactly.

## Test evidence

- `python/test/projectkoios/policy/docs/test__PolicyDocumentValidator.py` covers complete hierarchy resolution and duplicate-member rejection through `validate()`.
- `python/test/projectkoios/policy/docs/test__PolicyDocumentRenderer.py` exercises successful validation for the root collection and every maintained leaf.

## Source mapping

- python/src/projectkoios/policy/docs/validator.py
