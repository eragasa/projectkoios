# Subpackage `projectkoios.docs.base`

## Current responsibility

The subpackage defines thin semantic ABCs for complete documents, recursive
sections, paragraphs, equations, inline citations, bibliographies, bibliography
entries, and equation renderers. These types classify immutable state and the
projections a concrete owner must provide. They do not implement API models,
filesystem I/O, or a universal document schema.

The state-bearing boundaries inherit the exact
`projectkoios.base.DataObjectModel` hierarchy. Rendering-model classes are
behavior-only ABCs. Concrete values and format specializations remain in their
owning modules outside this subpackage.

## Public contract map

| Public symbol | Semantic state | Required behavior and invariant boundary |
| --- | --- | --- |
| `BaseDocument` | `document_id`, `title`, `author`, ordered `sections`, optional `bibliography` | Concrete documents own complete canonical `to_json()`/`from_json()` reconstruction and complete `to_md()`/`to_tex()` projections. Each output contract ends in exactly one newline. Filesystem persistence is excluded. |
| `BaseSection` | Nonempty title and ordered recursive content | Concrete sections convert to Markdown and TeX specializations while retaining semantic order and nesting. |
| `BaseParagraphPart` | `str` or `BaseInlineCitation` | Defines the portable paragraph-part inventory. Text may contain validated `$...$` spans. |
| `BaseParagraph` | Ordered paragraph parts | Concrete paragraphs render Markdown/web citations with an explicit `CitationStyle` and render TeX citations against an optional bibliography argument. |
| `BaseEquation` | Expression, optional label, optional visible tag | Concrete equations render deterministic display mathematics in Markdown and TeX. |
| `BaseEquationRenderingModel` | No state | Concrete models render a nonempty, single-line inline expression and a complete display equation. |
| `BaseInlineCitation` | Ordered citation keys and optional locator | Stores style-independent citation identity. It does not choose a human-readable or TeX citation syntax. |
| `BaseBibliographyEntry` | Exact citation key | Concrete entries provide one deterministic BibTeX entry. |
| `BaseBibliography` | Ordered entries | Concrete bibliographies resolve inline citations, emit TeX citation commands, and provide BibTeX, IEEE, and MLA projections. |

## Public method obligations

| Owner | Method | Required behavior |
| --- | --- | --- |
| `BaseDocument` | `to_json()` / `from_json()` | Complete canonical serialization and validated reconstruction of the concrete document family. |
| `BaseDocument` | `to_md()` / `to_tex()` | Complete deterministic projections ending in one newline. |
| `BaseSection` | `to_md()` / `to_tex()` | Create format-specialized values while retaining title, content order, and nesting. |
| `BaseParagraph` | `to_md()` / `to_tex()` | Render ordered text and citations using the supplied bibliography context. |
| `BaseEquation` | `to_md()` / `to_tex()` | Render one complete display equation. |
| `BaseEquationRenderingModel` | `render_inline()` | Render one nonempty, single-line mathematical expression. |
| `BaseEquationRenderingModel` | `render_equation()` | Render expression, optional tag, and optional label for one display equation. |
| `BaseBibliographyEntry` | `to_bib()` | Return one deterministic BibTeX entry. |
| `BaseBibliography` | `render_inline_citation()` | Resolve citation keys and optional locator into the selected human-readable style. |
| `BaseBibliography` | `render_tex_citation()` | Resolve citation keys and optional locator into a BibTeX-backed TeX command. |
| `BaseBibliography` | `to_bib()` | Return the complete deterministic BibTeX bibliography. |
| `BaseBibliography` | `to_IEEE()` / `to_MLA()` | Return complete deterministic human-readable bibliographies. |

## Boundary relationships

```text
BaseDocument
  -> ordered BaseSection values
  -> optional BaseBibliography

BaseSection
  -> nested BaseSection
  -> BaseParagraph
  -> BaseEquation

BaseParagraph
  -> text with inline $...$ spans
  -> BaseInlineCitation

BaseInlineCitation
  -> resolved by BaseBibliography during rendering
```

A semantic value stores no Markdown heading depth, LaTeX section command, or
writer path. Those values enter only at the corresponding projection or action
boundary. Citation identities likewise remain style-neutral until a
bibliography renders them.

## Reconstruction and rendering obligations

`BaseDocument` deliberately leaves its JSON schema to the concrete document
family. `from_json()` must validate schema identity, exact fields, represented
types, and semantic invariants before returning a concrete document. The base
does not infer fields or provide generic fallback decoding.

`BaseSection`, `BaseParagraph`, and `BaseEquation` separate semantic structure
from rendering state. Format-specific values may preserve the semantic tree but
must not mutate it. A bibliography is passed into paragraph or section rendering
because citation resolution is contextual projection state, not paragraph
identity.

## Test evidence

| Test | Covered contracts |
| --- | --- |
| `tests/projectkoios/docs/test__BaseDocument.py::test__BaseDocument__supports_complete_and_projected_formats` | Complete JSON reconstruction plus Markdown and TeX projection obligations for `BaseDocument`. |
| `tests/projectkoios/docs/test__Bibliography.py::test__Bibliography__supports_bibtex_and_markdown_web_styles` | `BaseBibliographyEntry`, `BaseBibliography`, and BibTeX/IEEE/MLA projections. |
| `tests/projectkoios/docs/test__Bibliography.py::test__InlineCitation__renders_in_different_markdown_styles` | `BaseInlineCitation`, `BaseParagraphPart`, `BaseParagraph`, style selection, bibliography resolution, and TeX citation commands. |
| `tests/projectkoios/docs/test__Section.py::test__Section__keeps_subsection_as_ordered_nested_block` | Recursive `BaseSection` content, paragraph/equation ordering, and format specialization. |
| `tests/projectkoios/docs/equations/test__EquationRenderingModel.py::test__Equation__uses_distinct_markdown_and_tex_rendering_models` | `BaseEquation` and display-equation model separation. |
| `tests/projectkoios/docs/equations/test__EquationRenderingModel.py::test__EquationRenderingModel__renders_inline_dollar_math` | `BaseEquationRenderingModel.render_inline()` in both formats. |

## Source mapping

- `src/python/projectkoios/docs/base/document.py`
- `src/python/projectkoios/docs/base/section.py`
- `src/python/projectkoios/docs/base/paragraph.py`
- `src/python/projectkoios/docs/base/equation.py`
- `src/python/projectkoios/docs/base/equation_rendering_model.py`
- `src/python/projectkoios/docs/base/inline_citation.py`
- `src/python/projectkoios/docs/base/bibliography_entry.py`
- `src/python/projectkoios/docs/base/bibliography.py`

## Navigation

- [Parent package](../index.md)
