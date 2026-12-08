<!-- Generated from specs/json/architecture/projectkoios/docs/diagrams/MermaidDiagram/index.json. -->

# Class MermaidDiagram

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/diagrams/MermaidDiagram/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/diagrams/MermaidDiagram/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/diagrams/MermaidDiagram/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.diagrams.mermaid-diagram`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `1f254f492283ee43225af23256e1c4357d74c444ed7046903944492997fd2bba`

## Current contract

`MermaidDiagram` is the concrete Mermaid implementation of abstract `Diagram`. It inherits the nonempty source invariant and implements deterministic Markdown and LaTeX source rendering without executing or validating Mermaid source.

## Rendering behavior

`to_md()` delegates collision-safe fenced rendering to `CodeBlock` with the exact `mermaid` info string. `to_tex()` preserves the Mermaid source in a deterministic verbatim environment; it does not claim visual Mermaid rendering. Mermaid interpretation and layout remain the responsibility of a capable consumer.

## Evidence

- `python/test/projectkoios/docs/test__Diagram.py` covers nominal inheritance, source validation, exact Mermaid fencing, LaTeX verbatim rendering, and source preservation.
- Architecture and Policy renderer tests cover structured Mermaid diagram composition.

## Navigation

- [Module](../index.md)
- [`Diagram`](../Diagram/index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/diagrams.py`
