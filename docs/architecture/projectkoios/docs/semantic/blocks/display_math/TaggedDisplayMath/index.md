<!-- Generated from specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/TaggedDisplayMath/index.json. -->

# Class TaggedDisplayMath

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/TaggedDisplayMath/index.json`](../../../../../../../../specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/TaggedDisplayMath/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/semantic/blocks/display_math/TaggedDisplayMath/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.semantic.blocks.display-math.tagged-display-math`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `d0ea7fba159350350454b4140e8a6c5dc6e3b945ef2efd40d0ebdbb4f46460bc`

## Current contract

TaggedDisplayMath is the version-two immutable display-mathematics record. It retains a closed equation, align, or gather environment; one through 4,096 exact TaggedDisplayMathRow values; notation; math_profile_id; and source_references. An equation contains exactly one tagged row. Align and gather contain at least one tagged row, with every remaining row explicitly suppressed or independently tagged.

Each TaggedDisplayMathRow retains one opaque expression and explicit tagged or suppressed numbering state. Tagged rows require a safe visible tag and may carry a separate safe label. Suppressed rows carry neither. Environment, row boundaries, tags, labels, profiles, and provenance are never inferred from expression text or position.

## Version boundary

SemanticDocumentV2 and SemanticTranscriptV2 admit TaggedDisplayMath through version-matched section and proof unions. The SemanticDocument v1 DisplayMath mapping, schema, reconstruction, exports, and canonical serialization remain unchanged.

## Excluded authority

- No parsing or scientific validation of opaque expressions.
- No renderer behavior, source-number inference, workflow, publication, or external mutation.
- No bulk or inferred migration from v1.

## Evidence

- `python/test/projectkoios/docs/semantic/test__semantic_document_v2_algebra.py`
- `typescript/tests/projectkoios/docs/semantic/semantic_data_objects_v2.test.ts`
- `specs/json/docs/semantic-document/schema/v2/schema.json`

## Navigation

- [Display-math module](../index.md)
- [Document blocks](../../index.md)
- [Semantic package](../../../index.md)

## Source mapping

- `python/src/projectkoios/docs/semantic/blocks/tagged_display_math.py`
- `typescript/src/projectkoios/docs/semantic/data_objects.ts`
