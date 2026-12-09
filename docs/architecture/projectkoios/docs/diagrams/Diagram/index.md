<!-- Generated from specs/json/architecture/projectkoios/docs/diagrams/Diagram/index.json. -->

# Class Diagram

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/diagrams/Diagram/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/diagrams/Diagram/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/diagrams/Diagram/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.diagrams.diagram`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `c0cd2f75d7aa7629bec8b31451e4d2b3553f630499fab5455595b00bc1e2b140`

## Current contract

`Diagram` is an abstract, frozen, slotted `DataObjectModel` containing nonempty source text independently of a concrete diagram notation. Semantic abstract naming retains `Diagram` rather than adding a `Base` prefix.

Concrete notation classes implement `to_md()` and `to_tex()` and own their rendering envelopes. The abstract boundary does not execute, parse, validate, or select a notation.

## Evidence

- `python/test/projectkoios/docs/test__Diagram.py` verifies that `Diagram` is abstract, `MermaidDiagram` is its nominal subtype, and the shared source invariant applies to the concrete class.

## Navigation

- [Module](../index.md)
- [`MermaidDiagram`](../MermaidDiagram/index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/diagrams.py`
