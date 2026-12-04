# Subpackage `projectkoios.docs.latex`

## Current responsibility

The subpackage specializes semantic equations, inline mathematics, prose, and
recursive sections into deterministic LaTeX projections. It owns TeX prose
escaping, inline-equation preservation, section-command depth, BibTeX citation
forwarding, block separation, and final-newline behavior. It does not own
bibliography records or filesystem writes.

## Public symbol map

| Module | Public symbol | Implementation behavior and invariants |
| --- | --- | --- |
| `equation_rendering_model.py` | `LatexEquationRenderingModel` | `render_inline()` validates a nonempty single-line expression and wraps it in `$...$`. `render_equation()` emits an `equation` environment with optional `\tag` and `\label` lines in that order. |
| `text.py` | `text_with_inline_equations_to_tex(value)` | Validates balanced inline equation spans, escapes TeX-sensitive characters only in prose, and preserves the equation expression and dollar delimiters unchanged. |
| `section.py` | `TexSection` | Frozen `Section` specialization with a nonnegative built-in integer `section_level`; recursively renders semantic blocks as LaTeX. |

## Prose escaping and inline math

`text_with_inline_equations_to_tex()` delegates delimiter validation to
`inline_equation_parts()`. Even-index parts are prose; odd-index parts are
inline equations. Prose uses the following exact escaping table:

| Input | TeX output |
| --- | --- |
| `\` | `\textbackslash{}` |
| `{`, `}` | `\{`, `\}` |
| `#`, `%`, `&`, `_` | Backslash-escaped character |
| `^` | `\textasciicircum{}` |
| `~` | `\textasciitilde{}` |

Equation spans are not escaped because their content is already mathematical
syntax. For example, prose `_` becomes `\_`, while `$a_b$` remains `$a_b$`.

## Recursive rendering algorithm

`TexSection.render()` performs a depth-first traversal that preserves the
original content order:

1. Choose `section`, `subsection`, `subsubsection`, `paragraph`, or
   `subparagraph` from the zero-based section level.
2. Cap deeper visible commands at `subparagraph` while retaining semantic
   nesting in the recursive traversal.
3. Strip the title, escape its prose, and preserve any validated inline math.
4. Recurse into nested `Section` values at `section_level + 1`.
5. Render `Paragraph` values with the supplied bibliography, producing
   BibTeX-backed citation commands.
6. Render `Equation` values with their default LaTeX equation model.
7. Join blocks with one blank line and end the section in one newline.

## Display-equation output shape

```tex
\begin{equation}
E = mc^2
\tag{1}
\label{eq:energy}
\end{equation}
```

The expression has trailing whitespace removed. Tag precedes label when both
are present.

## Error contract

| Condition | Result |
| --- | --- |
| Negative or non-built-in-integer `section_level` | `ValueError` |
| Empty or multiline inline equation expression | `ValueError` |
| Malformed `$...$` text passed for escaping | Propagated `TypeError` or `ValueError` from `inline_equation_parts()` |
| Inline citation with no bibliography | Propagated `ValueError` from `Paragraph` |

## Test evidence

| Test | Covered contracts |
| --- | --- |
| `tests/projectkoios/docs/equations/test__EquationRenderingModel.py::test__Equation__uses_distinct_markdown_and_tex_rendering_models` | Equation environment, tag/label order, and final newline. |
| `tests/projectkoios/docs/equations/test__EquationRenderingModel.py::test__EquationRenderingModel__renders_inline_dollar_math` | Inline expression rendering. |
| `tests/projectkoios/docs/test__Section.py::test__Section__keeps_subsection_as_ordered_nested_block` | Section-command depth, recursive ordering, inline-equation preservation, paragraph/equation rendering, and final newline. |
| `tests/projectkoios/docs/test__Bibliography.py::test__InlineCitation__renders_in_different_markdown_styles` | Prose conversion through `text_with_inline_equations_to_tex()` and TeX citation forwarding. |

## Source mapping

- `src/python/projectkoios/docs/latex/equation_rendering_model.py`
- `src/python/projectkoios/docs/latex/section.py`
- `src/python/projectkoios/docs/latex/text.py`

## Navigation

- [Parent package](../index.md)
