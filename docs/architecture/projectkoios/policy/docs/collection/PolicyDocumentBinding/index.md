<!-- Generated from specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentBinding/index.json. -->

# Class PolicyDocumentBinding

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentBinding/index.json`](../../../../../../../specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentBinding/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/collection/PolicyDocumentBinding/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.collection.policy-document-binding`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `017ed50a5b06a103e01fe874d9075149922b88ac83399a37c3b04674aa99fa56`

## Current contract

`PolicyDocumentBinding` retains exact authoritative `name` and repository-relative `source_path` fields. Configured validation correlates those fields with an optional `PolicyDocumentIndex` and generated `output_path`; both resolution values are absent or populated together.

## Boundary

- Typed JSON reconstruction produces unresolved bindings without placeholders.
- `require_document()` and `require_output_path()` reject unresolved semantic rendering.
- Exact mapping output excludes derived resolution state.

## Evidence

- `python/test/projectkoios/policy/docs/test__PolicyDocumentCollection.py` covers resolved binding traversal.
- `python/test/projectkoios/policy/docs/test__PolicyDocumentValidator.py` covers configured resolution of every authoritative reference.

## Source mapping

- `python/src/projectkoios/policy/docs/collection.py`
