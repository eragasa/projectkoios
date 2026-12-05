<!-- Generated from specs/json/architecture/projectkoios/policy/docs/collection/PolicyCollection/index.json. -->

# Class PolicyCollection

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/collection/PolicyCollection/index.json`](../../../../../../../specs/json/architecture/projectkoios/policy/docs/collection/PolicyCollection/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/collection/PolicyCollection/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.collection.policy-collection`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `e878fe81b880f4f093017032ebf003d2c136d674180cc7039232c2327d2b056c`

## Current contract

`PolicyCollection` is a frozen recursive node with a snake-case identity, nonempty title, and nonempty homogeneous `DataList` of nested `PolicyCollection` or `PolicyDocumentBinding` values. It is not independently an authoritative document.

## Boundary

- Nested nodes reconstruct exact `collection_id`, `title`, and `members` mappings.
- A node is either a branch of collections or a leaf collection of bindings.
- Local binding names are unique.
- Root-wide collection, source, and resolved Policy identity checks belong to `PolicyDocumentCollection`.

## Evidence

- `tests/projectkoios/policy/docs/test__PolicyDocumentCollection.py` covers homogeneous structure, traversal, nested lookup, and rejection of invalid nodes.

## Source mapping

- `src/python/projectkoios/policy/docs/collection.py`
