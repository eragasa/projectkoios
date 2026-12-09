<!-- Generated from specs/json/architecture/projectkoios/policy/docs/renderer/PolicyDocumentRenderer/index.json. -->

# Class PolicyDocumentRenderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/renderer/PolicyDocumentRenderer/index.json`](../../../../../../../specs/json/architecture/projectkoios/policy/docs/renderer/PolicyDocumentRenderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/renderer/PolicyDocumentRenderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.renderer.policy-document-renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `dcd7b16b16ba74dccd75ba0d83bd885eae1714cb8eebc4686cc3499e27b21093`

## Current contract

`PolicyDocumentRenderer` consumes one existing validator, delegates semantic Markdown to `PolicyDocumentIndex` or `PolicyDocumentCollection`, and adds generated-file provenance, source links and commands, family identity metadata, and SHA-256 of exact authoritative bytes.

## Filesystem boundary

- Derived output must remain beneath the repository `docs` tree.
- `write()` creates parent directories and writes exact rendered bytes.
- `check()` accepts only a regular non-symlinked byte-identical output.
- The renderer grants no policy acceptance, release, or publication authority.

## Evidence

- `python/test/projectkoios/policy/docs/test__PolicyDocumentRenderer.py` verifies every configured leaf and collection output remains byte-current.
- Leaf and collection model tests cover semantic Markdown and LaTeX delegated by this renderer.

## Source mapping

- `python/src/projectkoios/policy/docs/renderer.py`
