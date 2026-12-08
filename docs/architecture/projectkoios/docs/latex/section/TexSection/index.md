<!-- Generated from specs/json/architecture/projectkoios/docs/latex/section/TexSection/index.json. -->

# Class TexSection

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/latex/section/TexSection/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/latex/section/TexSection/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/latex/section/TexSection/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.latex.section.tex-section`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `bbb01e39b6c4fa2b9465436d9c722aed57d97e0362dcb7aef5b69afb932e7db3`

## Current contract

`TexSection` is a frozen `DocumentSection` specialization with a nonnegative section level. Section commands cap at `subparagraph`. Paragraphs, equations, bullet and numbered lists, tables, code, Mermaid source, and nested sections retain semantic order and use optional bibliography context.

## Evidence

- `python/test/projectkoios/docs/test__DocumentSection.py` verifies recursive LaTeX rendering across the universal component vocabulary.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/latex/section.py`
