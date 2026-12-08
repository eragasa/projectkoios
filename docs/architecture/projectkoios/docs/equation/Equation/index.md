<!-- Generated from specs/json/architecture/projectkoios/docs/equation/Equation/index.json. -->

# Class Equation

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/equation/Equation/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/equation/Equation/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/equation/Equation/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.equation.equation`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `f474a8ea6fdfd78f4d935864c16d73c503c12185cc91583d278dd6a3e6086d50`

## Current contract

`Equation` is the complete frozen universal display-equation value; no separate base class exists. It owns a nonempty expression and optional single-line label and visible tag. Markdown and LaTeX output use supplied or default `EquationRenderingModel` implementations.

## Evidence

- `python/test/projectkoios/docs/equations/test__Equation.py` covers complete state retention and distinct Markdown and LaTeX display outputs.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/equation.py`
