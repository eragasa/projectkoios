<!-- Generated from specs/json/architecture/projectkoios/docs/md/equation_rendering_model/MarkdownEquationRenderingModel/index.json. -->

# Class MarkdownEquationRenderingModel

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/md/equation_rendering_model/MarkdownEquationRenderingModel/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/md/equation_rendering_model/MarkdownEquationRenderingModel/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/md/equation_rendering_model/MarkdownEquationRenderingModel/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.md.equation-rendering-model.markdown-equation-rendering-model`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `6b5341be9e3d5041f768c33afdc6247f0c6930b24a5412245f6fbe7791bc5369`

## Current contract

`MarkdownEquationRenderingModel` implements `EquationRenderingModel` using dollar-delimited inline mathematics and fenced display mathematics with optional tags and labels.

## Evidence

- `tests/projectkoios/docs/equations/test__Equation.py` and `test__EquationRenderingModel.py` cover display and inline output.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/md/equation_rendering_model.py`
