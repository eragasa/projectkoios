<!-- Generated from specs/json/architecture/projectkoios/docs/diagrams/index.json. -->

# Module projectkoios.docs.diagrams

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/diagrams/index.json`](../../../../../specs/json/architecture/projectkoios/docs/diagrams/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/diagrams/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.diagrams`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `d251e4a9d8fab837a1131c5f235b1352b42b6cfafd385eb2be7eb00642bc7d62`

## Current responsibility

The module owns the notation-independent semantic diagram boundary and the current concrete Mermaid implementation. A diagram preserves notation source without treating the represented value as executable code.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `Diagram` | Abstract semantic diagram with a shared nonempty source invariant. |
| `MermaidDiagram` | Concrete Mermaid source with deterministic fenced Markdown rendering. |

## Relationships

```mermaid
classDiagram
    class Diagram {
        <<abstract>>
        +source: str
        +to_md() str
    }
    class MermaidDiagram {
        +to_md() str
    }
    Diagram <|-- MermaidDiagram
```

## Navigation

- [`Diagram`](Diagram/index.md)
- [`MermaidDiagram`](MermaidDiagram/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/docs/diagrams.py`
