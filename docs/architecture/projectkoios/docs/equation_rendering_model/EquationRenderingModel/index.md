<!-- Generated from specs/json/architecture/projectkoios/docs/equation_rendering_model/EquationRenderingModel/index.json. -->

# Class EquationRenderingModel

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/equation_rendering_model/EquationRenderingModel/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/equation_rendering_model/EquationRenderingModel/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/equation_rendering_model/EquationRenderingModel/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.equation-rendering-model.equation-rendering-model`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `6625b667530ee75468a9212277adde3daf06b3970226570db15ca84438e27930`

## Current contract

`EquationRenderingModel` is the semantic abstract collaborator for rendering nonempty inline mathematical expressions and complete `Equation` values. It uses no `Base` prefix because the abstraction itself names the semantic role; `MarkdownEquationRenderingModel` and `LatexEquationRenderingModel` provide output-specific syntax.

## Evidence

- `tests/projectkoios/docs/equations/test__EquationRenderingModel.py` verifies both concrete implementations satisfy the shared role and render deterministic inline mathematics.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/equation_rendering_model.py`
