<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/index.json. -->

# Module projectkoios.docs.semantic.blocks.display_math

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.blocks.display-math`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `e613e1929bdb4b1d38a357661d85747f4b6878e1a40213b091239aa4d41bd0bf`

## Current responsibility

The module defines the immutable presentation-neutral DisplayMath record for one opaque display expression. Python is authoritative for exact semantic reconstruction, and the runtime-frozen TypeScript DisplayMath DataObject mirrors the same fields and validation bounds used by the SemanticDocument v1 profile without adding a codec or renderer.

## Current compatibility boundary

The DisplayMath shape used by the SemanticDocument v1 profile contains expression, notation, math_profile_id, optional label, and source_references. It has no display-environment field and no visible-tag field. The optional label is a semantic cross-reference identity rather than rendered numbering, and no owner may reinterpret it as a visible tag.

A required equation, align, or gather environment and explicit visible tag would change the represented semantic state. That evolution must retain unchanged v1 mapping and canonical-serialization behavior and introduce a separately reviewed version boundary before implementation; silent defaults, positional numbering, label reuse, and content-derived inference are excluded.

## Excluded authority

- No interpretation or scientific validation of the opaque expression.
- No Markdown, LaTeX, HTML, PDF, or Notes rendering.
- No extraction, source-number inference, citekey composition, workflow, persistence, publication, or external mutation.

## Navigation

- [`DisplayMath`](DisplayMath/index.md)
- [Document blocks](../index.md)
- [Semantic package](../../index.md)

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_algebra.py`
- `typescript/tests/projectkoios/docs/semantic/semantic_data_objects.test.ts`
- `specs/json/docs/semantic-document/schema/v1/schema.json`

## Source mapping

- `python/src/projectkoios/docs/semantic/blocks/display_math.py`
- `typescript/src/projectkoios/docs/semantic/data_objects.ts`
