<!-- Generated from specs/json/architecture/projectkoios/policy/docs/index.json. -->

# Subpackage projectkoios.policy.docs

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/index.json`](../../../../../specs/json/architecture/projectkoios/policy/docs/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `938ea9b9d35e6f4772633072484b23fa95865f72ac82b25bae9400b38eaf7548`

## Current responsibility

The subpackage owns inherited semantic Policy leaf and collection-root documents composed from universal components, strict source and reference validation, deterministic rendering, contained checks and writes, and explicit recursive collection nodes. It does not reconstruct JSON from Markdown or grant policy acceptance, release, or publication authority.

## Public symbol map

| Module | Public symbol | Responsibility |
| --- | --- | --- |
| `index.py` | `PolicyDocumentSection`, `PolicyDocumentIndex` | `DocumentSection` and `BaseDocument` specializations with exact wire reconstruction and semantic Markdown and LaTeX. |
| `collection.py` | `PolicyDocumentBinding`, `PolicyCollection`, `PolicyDocumentCollection` | Exact references, nested collection nodes, and the inherited authoritative collection-root document. |
| `validator.py` | `ValidatedPolicyDocument`, `PolicyDocumentValidator` | Correlated validated source state, configuration-derived rendering context, and semantic policy validation. |
| `renderer.py` | `PolicyDocumentRenderer` | Deterministic Markdown rendering, configuration-derived output containment, checks, and writes through an existing validator. |

## Navigation

- [Policy leaf documents](index/index.md)
- [Policy document collections](collection/index.md)
- [Policy document validation](validator/index.md)
- [Policy document rendering](renderer/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/policy/docs/__init__.py`
- `src/python/projectkoios/policy/docs/index.py`
- `src/python/projectkoios/policy/docs/collection.py`
- `src/python/projectkoios/policy/docs/validator.py`
- `src/python/projectkoios/policy/docs/renderer.py`
