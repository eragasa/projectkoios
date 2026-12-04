# Subpackage `projectkoios.docs`

## Current responsibility

The subpackage owns portable semantic-document values and deterministic JSON,
Markdown, LaTeX, citation, bibliography, collection, and document-writing
boundaries. Semantic values remain independent of API frameworks and external
scientific record owners.

Concrete values are frozen dataclasses. Format-neutral sections specialize into
Markdown or LaTeX renderers without changing the underlying semantic tree.
Filesystem effects are isolated in the document-writing subpackage. Package
initializers do not aggregate or re-export domain classes.

## Root public symbol map

| Module | Public symbol | Implementation behavior and invariants |
| --- | --- | --- |
| `document_format.py` | `DocumentFormat` | Closed `StrWireEnum` vocabulary: `json`, `markdown`, and `tex`. The writer uses it to select projection and required suffix. |
| `citation_style.py` | `CitationStyle` | Closed `StrWireEnum` vocabulary: `IEEE` and `MLA`. It selects human-readable citation rendering without changing citation identity. |
| `inline_math.py` | `inline_equation_parts(value)` | Splits ordinary text at `$` delimiters into alternating prose/equation parts. Delimiters must balance; equation spans must be nonempty and single-line. |
| `inline_citation.py` | `InlineCitation` | Frozen citation value with a nonempty tuple of unique, nonempty string keys and an optional nonempty, single-line locator. |
| `equation.py` | `Equation` | Frozen display equation with a nonblank expression and optional nonempty, single-line label and tag. `to_md()` and `to_tex()` accept an optional rendering model and otherwise select the package default. |
| `paragraph.py` | `ParagraphPart` | Concrete paragraph-part inventory: `str` or `InlineCitation`. |
| `paragraph.py` | `Paragraph` | Frozen, nonempty tuple of text and citations. Text must be nonempty and must contain valid inline-equation delimiters. Rendering preserves order and appends one newline. |
| `section.py` | `SectionContent` | Recursive inventory: `Section`, `Paragraph`, or `Equation`. |
| `section.py` | `Section` | Frozen format-neutral section with a nonblank title and built-in tuple content. Titles use the same inline-equation validation as paragraph text. |
| `collections.py` | `DocumentCollection[DocumentT]` | Frozen sequence preserving insertion order while requiring `BaseDocument` items with unique, nonempty `document_id` values. |

## Inline mathematics

Inline equations are not separate document objects. They are ordinary text
spans delimited by balanced dollar signs, for example:

```text
hello, this is an equation $E = mc^2$
```

`inline_equation_parts()` returns alternating prose and equation strings. An
odd tuple index is always equation content. The function rejects wrong input
types, unbalanced delimiters, empty `$$` inline spans, and equations containing
line breaks. Markdown leaves validated text unchanged. LaTeX escapes prose but
preserves equation content and delimiters.

`Equation` is reserved for display mathematics. It delegates to a supplied
`BaseEquationRenderingModel` when one is given, enabling a caller-owned output
model without changing equation state.

## Citation and paragraph flow

```text
InlineCitation(citation_keys, locator)
  -> stored in Paragraph.parts beside ordinary text
  -> Paragraph.to_md(bibliography, citation_style)
     -> bibliography.render_inline_citation(...)
  -> Paragraph.to_tex(bibliography)
     -> bibliography.render_tex_citation(...)
```

A bibliography is required only if a paragraph actually encounters an inline
citation during rendering. Text-only paragraphs may render with `None`.
`Paragraph.to_md()` preserves `$...$` spans and joins rendered parts without
injecting spaces. `Paragraph.to_tex()` escapes prose through
`text_with_inline_equations_to_tex()` and keeps BibTeX-backed citation commands
in their original part position.

## Section specialization and rendering flow

```text
Section(title, ordered content)
  -> to_md(heading_level)
  -> MarkdownSection.render(bibliography, citation_style)

Section(title, ordered content)
  -> to_tex(section_level)
  -> TexSection.render(bibliography)
```

Specialization copies the same title and content into an immutable
format-specific section carrying only its starting depth. Recursive rendering
preserves the original block order. A nested `Section` increments depth; a
`Paragraph` renders with the current bibliography; an `Equation` renders using
its default model. Details of heading caps, TeX commands, and escaping are in
the format subpackage pages.

## Collection behavior

`DocumentCollection` implements `Sequence`: iteration and indexing preserve the
input tuple, and slices return tuples. `find(document_id=...)` returns the first
exact identity match or `None`; uniqueness guarantees at most one result.
`require(document_id=...)` returns that document or raises `KeyError` with the
missing identity. Construction rejects non-tuples, non-document values, empty
or non-string identities, and duplicates.

## Error contract

| Value or operation | Rejected state |
| --- | --- |
| `inline_equation_parts` | Non-string input, unbalanced `$`, empty equation span, or multiline equation span. |
| `InlineCitation` | Empty/non-tuple keys, empty/non-string key, duplicate key, or empty/multiline locator. |
| `Equation` | Blank expression or empty/multiline optional label/tag. |
| `Paragraph` | Empty/non-tuple parts, empty text, malformed inline equation, or unsupported part type. |
| `Paragraph` rendering | Inline citation encountered without a bibliography. |
| `Section` | Blank title, malformed title equation, non-tuple content, or unsupported block type. |
| `DocumentCollection` | Non-tuple input, non-document item, invalid identity, or duplicate identity. |

## Test evidence

| Test | Covered contracts |
| --- | --- |
| `tests/projectkoios/docs/test__Bibliography.py::test__InlineCitation__renders_in_different_markdown_styles` | `CitationStyle`, `InlineCitation`, `ParagraphPart`, `Paragraph`, inline `$...$` preservation, bibliography lookup, and format-dependent citations. |
| `tests/projectkoios/docs/equations/test__EquationRenderingModel.py::test__Equation__uses_distinct_markdown_and_tex_rendering_models` | `Equation` display state and default model delegation. |
| `tests/projectkoios/docs/test__Section.py::test__Section__keeps_subsection_as_ordered_nested_block` | `SectionContent`, `Section`, `inline_equation_parts`, `Paragraph`, `Equation`, recursive order, and both specialization flows. |
| `tests/projectkoios/docs/test__DocumentCollection.py::test__DocumentCollection__preserves_order_and_identity_lookup` | Sequence behavior, exact `find()`, and `require()`. |
| `tests/projectkoios/docs/test__DocumentCollection.py::test__DocumentCollection__rejects_duplicate_document_identity` | Unique document identity invariant. |
| `tests/projectkoios/docs/writing/test__DocumentWriter.py` | `DocumentFormat` projection selection through the writer boundary. |

## Navigation

- [Base document boundaries](base/index.md)
- [Markdown projections](md/index.md)
- [LaTeX projections](latex/index.md)
- [Document writing](writing/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/docs/document_format.py`
- `src/python/projectkoios/docs/citation_style.py`
- `src/python/projectkoios/docs/inline_math.py`
- `src/python/projectkoios/docs/inline_citation.py`
- `src/python/projectkoios/docs/equation.py`
- `src/python/projectkoios/docs/paragraph.py`
- `src/python/projectkoios/docs/section.py`
- `src/python/projectkoios/docs/collections.py`
