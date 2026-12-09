<!-- Generated from specs/json/architecture/projectkoios/base/index.json. -->

# Module projectkoios.base

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/base/index.json`](../../../../specs/json/architecture/projectkoios/base/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/base/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.base`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `2f96921cbd0b9f6fb0e597e478ffe013b85a359d50e9ce56f62dbec2f48547cd`

## Current responsibility

The module defines the exact thin abstract hierarchy for struct-like represented state and function-like operations. `BaseObject` is the architecture classification containing the `DataObject` and `DataObjectActionizer` roles; it is deliberately not a Python class or public symbol.

The hierarchy supplies classification and typed operation boundaries only. It provides no persistence, validation framework, automatic serialization, dependency injection, orchestration, or shared mutable state. Concrete semantic classes retain their domain names rather than acquiring a mandatory `Actionizer` suffix.

## Exact hierarchy

```mermaid
classDiagram
    class BaseObjectClassification {
        <<architecture classification only>>
    }
    class DataObject {
        <<abstract>>
        +__init__()
    }
    class DataObjectModel {
        <<abstract>>
    }
    class DataObjectActionRequest {
        <<abstract>>
    }
    class DataObjectActionResult {
        <<abstract>>
    }
    class DataObjectActionizer {
        <<abstract generic>>
        +action(request) ResultT
    }
    BaseObjectClassification --> DataObject : includes
    BaseObjectClassification --> DataObjectActionizer : includes
    DataObjectModel --|> DataObject
    DataObjectActionRequest --|> DataObjectModel
    DataObjectActionResult --|> DataObjectModel
    DataObjectActionizer --> DataObjectActionRequest : accepts RequestT
    DataObjectActionizer --> DataObjectActionResult : returns ResultT
```

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `DataObject` | Struct-like abstract boundary for one complete represented value. |
| `DataObjectModel` | Abstract specialization identifying an immutable DataObject implementation. |
| `DataObjectActionRequest` | Immutable complete input record for one data-object action. |
| `DataObjectActionResult` | Immutable complete result record returned by one data-object action. |
| `DataObjectActionizer` | Generic function-like abstract boundary mapping one typed request to one typed result. |

## Navigation

- [`DataObject`](DataObject/index.md)
- [`DataObjectModel`](DataObjectModel/index.md)
- [`DataObjectActionRequest`](DataObjectActionRequest/index.md)
- [`DataObjectActionResult`](DataObjectActionResult/index.md)
- [`DataObjectActionizer`](DataObjectActionizer/index.md)
- [Parent package](../index.md)

## Source and evidence mapping

- `python/src/projectkoios/base.py`
- `python/test/projectkoios/base/`
- `specs/json/policy/python/code.json` governs the BaseObject classification and exact hierarchy.
