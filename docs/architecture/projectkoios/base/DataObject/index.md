<!-- Generated from specs/json/architecture/projectkoios/base/DataObject/index.json. -->

# Class DataObject

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/base/DataObject/index.json`](../../../../../specs/json/architecture/projectkoios/base/DataObject/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/base/DataObject/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.base.data-object`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `b977036e03a0a79fe849466a842b877027a92187a428bf6cd4e9c08dd481d0e6`

## Current contract

`DataObject` is the thin abstract struct-like boundary for represented domain state or values. Its abstract initializer requires each concrete implementation to define construction of one complete value.

A concrete DataObject owns its intrinsic invariants and may expose valid cheap deterministic behavior. The base class adds no fields, storage, serializer, validation framework, identity generator, or mutable lifecycle.

## Boundary

- `DataObject` is one of the two roles included by the architectural `BaseObject` classification.
- Immutable implementations specialize `DataObjectModel` rather than adding another shared base.

## Evidence

- `python/test/projectkoios/base/test__DataObject.py` verifies that `DataObject` is abstract and owns only the abstract `__init__` contract.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `python/src/projectkoios/base.py`
