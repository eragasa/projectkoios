<!-- Generated from specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentBinding/index.json. -->

# Class PolicyDocumentBinding

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentBinding/index.json`](../../../../../../../specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentBinding/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentBinding/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.collection.policy-document-binding`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `079b976ac7e86cd74b1312f15b31b8a129534503e631e1f7e2397574f7fd1f94`

## Current contract

`PolicyDocumentBinding` retains exact authoritative `name` and repository-relative `source_path` fields. Configured validation correlates those fields with an optional `PolicyDocumentIndex` and generated `output_path`; both resolution values are absent or populated together.

## Boundary

- Typed JSON reconstruction produces unresolved bindings without placeholders.
- `require_document()` and `require_output_path()` reject unresolved semantic rendering.
- Exact mapping output excludes derived resolution state.

## Evidence

- `tests/projectkoios/policy/docs/test__PolicyDocumentCollection.py` covers resolved binding traversal.
- `tests/projectkoios/policy/docs/test__PolicyDocumentValidator.py` covers configured resolution of every authoritative reference.

## Source mapping

- `src/python/projectkoios/policy/docs/collection.py`
