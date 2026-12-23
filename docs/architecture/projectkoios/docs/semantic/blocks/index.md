<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/blocks/index.json. -->

# Subpackage projectkoios.docs.semantic.blocks

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/blocks/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/semantic/blocks/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/blocks/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.blocks`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `e812df207416fed6f42a2ff46c3c6afac2ba9adb45700242073460a151685054`

## Current responsibility

The subpackage owns the closed presentation-neutral document-block families: code, diagrams, display mathematics, lists, paragraphs, proofs, recursive sections, and tables. The common namespace makes block imports predictable without introducing renderer or workflow authority.

Display mathematics in the SemanticDocument v1 profile is currently represented by the display_math module contract. Its optional semantic label remains distinct from any visible equation tag, and its opaque expression remains distinct from presentation-environment selection. Neither missing state may be reconstructed by a renderer or downstream consumer.

## Navigation

- [Display mathematics](display_math/index.md)
- [Parent semantic package](../index.md)

## Source mapping

- `python/src/projectkoios/docs/semantic/blocks/`
