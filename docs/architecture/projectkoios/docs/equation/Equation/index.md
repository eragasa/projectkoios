<!-- Generated from specs/json/architecture/projectkoios/docs/equation/Equation/index.json. -->

# Class Equation

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/equation/Equation/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/equation/Equation/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/equation/Equation/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.equation.equation`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7a7e243006927491b52800daa6f95fa045c5c5345fd4526cd1bfcd6070ddf5b1`

## Current contract

`Equation` is the complete frozen universal display-equation value; no separate base class exists. It owns a nonempty expression and optional single-line label and visible tag. Markdown and LaTeX output use supplied or default `EquationRenderingModel` implementations.

## Evidence

- `tests/projectkoios/docs/equations/test__Equation.py` covers complete state retention and distinct Markdown and LaTeX display outputs.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/equation.py`
