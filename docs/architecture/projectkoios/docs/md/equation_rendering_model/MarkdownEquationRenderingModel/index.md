<!-- Generated from specs/json/architecture/projectkoios/docs/md/equation_rendering_model/MarkdownEquationRenderingModel/index.json. -->

# Class MarkdownEquationRenderingModel

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/md/equation_rendering_model/MarkdownEquationRenderingModel/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/md/equation_rendering_model/MarkdownEquationRenderingModel/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/md/equation_rendering_model/MarkdownEquationRenderingModel/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.md.equation-rendering-model.markdown-equation-rendering-model`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `2a66ad2d618f08f0bef70f1025d46202ef7c7a9ffb1f84f9825859351bfbec2a`

## Current contract

`MarkdownEquationRenderingModel` implements `EquationRenderingModel` using dollar-delimited inline mathematics and fenced display mathematics with optional tags and labels.

## Evidence

- `python/test/projectkoios/docs/equations/test__Equation.py` and `test__EquationRenderingModel.py` cover display and inline output.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/md/equation_rendering_model.py`
