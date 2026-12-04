# Subpackage `projectkoios.docs.md`

## Current responsibility

The subpackage specializes semantic equations and recursive sections into
deterministic Markdown projections. It owns MathJax display syntax,
Markdown-heading depth, citation-style forwarding, block separation, and final
newline behavior while retaining the format-neutral document tree.

## Public symbol map

| Public symbol | Implementation behavior and invariants |
| --- | --- |
| `MarkdownEquationRenderingModel` | `render_inline()` validates a nonempty single-line expression and wraps it as `$expression$`. `render_equation()` emits a `$$` block, strips only trailing expression whitespace, then emits optional `\tag{...}` and `\label{...}` lines in that order. Output ends in one newline. |
| `MarkdownSection` | Frozen `Section` specialization with a positive built-in integer `heading_level`. `render()` accepts an optional bibliography and a `CitationStyle`, then recursively renders the semantic tree. |

## Recursive rendering algorithm

`MarkdownSection.render()` validates that `citation_style` is a
`CitationStyle`, then performs a depth-first traversal that preserves the
original content order:

1. Render the current title as `#` characters plus one space and the stripped
   title.
2. Cap the visible heading marker at six `#` characters while continuing to
   preserve semantic nesting.
3. Recurse into nested `Section` values at `heading_level + 1`.
4. Render `Paragraph` values with the supplied bibliography and citation style.
5. Render `Equation` values with their default Markdown equation model.
6. Join all blocks with one blank line and end the complete section in exactly
   one newline.

Citation and bibliography state are rendering inputs, not fields on
`MarkdownSection`. A missing bibliography is valid for a tree without inline
citations and fails only when paragraph rendering encounters a citation.

## Output shape

```text
## Section title

Paragraph text with $k^2$ inline math.

$$
E = mc^2
\tag{1}
\label{eq:energy}
$$

### Nested title
```

## Error contract

| Condition | Result |
| --- | --- |
| Nonpositive or non-built-in-integer `heading_level` | `ValueError` |
| Non-`CitationStyle` render argument | `TypeError` |
| Empty or multiline inline equation expression | `ValueError` |
| Inline citation with no bibliography | Propagated `ValueError` from `Paragraph` |

## Test evidence

| Test | Covered contracts |
| --- | --- |
| `tests/projectkoios/docs/equations/test__EquationRenderingModel.py::test__Equation__uses_distinct_markdown_and_tex_rendering_models` | MathJax display envelope, tag/label order, and final newline. |
| `tests/projectkoios/docs/equations/test__EquationRenderingModel.py::test__EquationRenderingModel__renders_inline_dollar_math` | Inline expression rendering. |
| `tests/projectkoios/docs/test__Section.py::test__Section__keeps_subsection_as_ordered_nested_block` | Heading depth, content ordering, paragraph/equation rendering, recursion, blank-line separation, and final newline. |
| `tests/projectkoios/docs/test__Bibliography.py::test__InlineCitation__renders_in_different_markdown_styles` | Citation-style forwarding used by Markdown section rendering. |

## Source mapping

- `src/python/projectkoios/docs/md/equation_rendering_model.py`
- `src/python/projectkoios/docs/md/section.py`

## Navigation

- [Parent package](../index.md)
