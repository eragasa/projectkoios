<!-- Generated from specs/json/architecture/projectkoios/docs/latex/equation_rendering_model/LatexEquationRenderingModel/index.json. -->

# Class LatexEquationRenderingModel

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/latex/equation_rendering_model/LatexEquationRenderingModel/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/latex/equation_rendering_model/LatexEquationRenderingModel/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/latex/equation_rendering_model/LatexEquationRenderingModel/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.latex.equation-rendering-model.latex-equation-rendering-model`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `101048bea3a6014f67b637e346c6107b345dc0c845330fce68ff5b116c35363a`

## Current contract

`LatexEquationRenderingModel` implements `EquationRenderingModel` using dollar-delimited inline mathematics and equation environments with optional tags and labels.

## Evidence

- `python/test/projectkoios/docs/equations/test__Equation.py` and `test__EquationRenderingModel.py` cover display and inline output.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/latex/equation_rendering_model.py`
