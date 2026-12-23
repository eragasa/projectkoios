<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/index.json. -->

# Module projectkoios.docs.semantic.blocks.display_math

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.blocks.display-math`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `1145361ee018d40bb9818372cd833365f6eb21d4c4976e096db5c1f08712b0c5`

## Current responsibility

The module owns two explicitly versioned immutable presentation-neutral display families. DisplayMath remains the exact v1 single-expression contract. TaggedDisplayMath and TaggedDisplayMathRow provide the v2 structured environment, row, numbering, visible-tag, and label state. Python is authoritative for exact reconstruction, and runtime-frozen TypeScript DataObjects mirror both families without adding renderer authority.

## Current compatibility boundary

The DisplayMath shape used by the SemanticDocument v1 profile contains expression, notation, math_profile_id, optional label, and source_references. It has no display-environment field and no visible-tag field. The optional label is a semantic cross-reference identity rather than rendered numbering, and no owner may reinterpret it as a visible tag.

The reviewed v2 boundary requires an equation to contain exactly one tagged row and requires align or gather to contain at least one tagged row. Every remaining row is explicitly suppressed or independently tagged. V1 mapping and canonical-serialization behavior remain unchanged; silent defaults, positional numbering, label reuse, and content-derived inference are excluded.

## Excluded authority

- No interpretation or scientific validation of the opaque expression.
- No Markdown, LaTeX, HTML, PDF, or Notes rendering.
- No extraction, source-number inference, citekey composition, workflow, persistence, publication, or external mutation.

## Navigation

- [`DisplayMath`](DisplayMath/index.md)
- [`TaggedDisplayMath`](TaggedDisplayMath/index.md)
- [Document blocks](../index.md)
- [Semantic package](../../index.md)

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_algebra.py`
- `python/test/projectkoios/docs/semantic/test__semantic_document_v2_algebra.py`
- `typescript/tests/projectkoios/docs/semantic/semantic_data_objects.test.ts`
- `typescript/tests/projectkoios/docs/semantic/semantic_data_objects_v2.test.ts`
- `specs/json/docs/semantic-document/schema/v1/schema.json`
- `specs/json/docs/semantic-document/schema/v2/schema.json`

## Source mapping

- `python/src/projectkoios/docs/semantic/blocks/display_math.py`
- `python/src/projectkoios/docs/semantic/blocks/tagged_display_math.py`
- `typescript/src/projectkoios/docs/semantic/data_objects.ts`
