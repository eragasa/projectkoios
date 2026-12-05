<!-- Generated from specs/json/architecture/projectkoios/docs/diagrams/Diagram/index.json. -->

# Class Diagram

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/diagrams/Diagram/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/diagrams/Diagram/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/diagrams/Diagram/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.diagrams.diagram`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `c1875f70ba15b15fe27e88299663182c3c8974d925296b8e5cd62ad441739310`

## Current contract

`Diagram` is an abstract, frozen, slotted `DataObjectModel` containing nonempty source text independently of a concrete diagram notation. Semantic abstract naming retains `Diagram` rather than adding a `Base` prefix.

Concrete notation classes implement `to_md()` and `to_tex()` and own their rendering envelopes. The abstract boundary does not execute, parse, validate, or select a notation.

## Evidence

- `tests/projectkoios/docs/test__Diagram.py` verifies that `Diagram` is abstract, `MermaidDiagram` is its nominal subtype, and the shared source invariant applies to the concrete class.

## Navigation

- [Module](../index.md)
- [`MermaidDiagram`](../MermaidDiagram/index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/diagrams.py`
