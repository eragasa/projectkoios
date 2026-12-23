<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/DisplayMath/index.json. -->

# Class DisplayMath

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/DisplayMath/index.json`](../../../../../../../../specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/DisplayMath/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/DisplayMath/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.blocks.display-math.display-math`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `ebe7cb5e4ea70d89033751986a8926e85c28517a3175ea553809b1bbbc4f57fe`

## Current contract

DisplayMath is the immutable semantic record used by the SemanticDocument v1 profile for one opaque display expression. Its stable discriminator is display_math. expression is nonempty opaque text, notation is an exact MathNotation, math_profile_id identifies owner-defined expression conventions, label is an optional semantic cross-reference identity, and source_references retains bounded evidence spans.

Python field names use snake_case and TypeScript constructor inputs use camelCase while preserving the same represented state, closed notation vocabulary, exact item types, and cardinality bounds. Public SemanticDocument mapping and JSON reconstruction preserve the v1 DisplayMath shape exactly.

## Environment and tag boundary

The current record does not select equation, align, gather, or any other rendering environment and does not carry a visible equation tag. label cannot substitute for a visible tag because cross-reference identity and displayed numbering are independent semantic values. Owners must not derive either missing value from the expression, source references, source order, labels, or collection position.

A tagged-display evolution must first define a closed environment vocabulary, a required nonempty visible tag, the relation to label, and an explicit compatibility and migration boundary. Unchanged v1 mappings must retain canonical bytes; implementation architecture and evidence must be updated in the same later vertical slice as any new semantic profile.

## Rendering separation

DisplayMath stores reviewed semantic state but does not render it. Markdown, LaTeX, HTML, Notes, and other presentation consumers may preserve only state present in the selected semantic contract and may not invent numbering, choose an environment, qualify tags with citekeys, or interpret mathematical correctness.

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_algebra.py`
- `typescript/tests/projectkoios/docs/semantic/semantic_data_objects.test.ts`
- `python/test/projectkoios/docs/renderers/test__document_renderers.py`
- `specs/json/docs/semantic-document/schema/v1/schema.json`

## Navigation

- [Module](../index.md)
- [Document blocks](../../index.md)
- [Semantic package](../../../index.md)

## Source mapping

- `python/src/projectkoios/docs/semantic/blocks/display_math.py`
- `typescript/src/projectkoios/docs/semantic/data_objects.ts`
