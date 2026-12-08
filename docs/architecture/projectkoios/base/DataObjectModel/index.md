<!-- Generated from specs/json/architecture/projectkoios/base/DataObjectModel/index.json. -->

# Class DataObjectModel

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/base/DataObjectModel/index.json`](../../../../../specs/json/architecture/projectkoios/base/DataObjectModel/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/base/DataObjectModel/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.base.data-object-model`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `556efff7f088b08788226963fde01c1e3f259cdbe3bfcf17fdcea93526af3c27`

## Current contract

`DataObjectModel` is the abstract `DataObject` specialization identifying immutable represented values. It adds no fields or abstract methods; concrete dataclasses supply their complete state and immutability mechanics.

## Boundary

- Request and result records specialize `DataObjectActionRequest` and `DataObjectActionResult`, which inherit this boundary.
- Domain records may inherit `DataObjectModel` directly when they are not operation inputs or outputs.
- The class provides no universal JSON, equality, persistence, or schema behavior.

## Evidence

- `python/test/projectkoios/base/test__DataObjectModel.py` verifies that a representative frozen model is both a `DataObjectModel` and `DataObject` instance.
- Repository, serialization, document, Policy, and Tasks tests exercise concrete `DataObjectModel` implementations.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `python/src/projectkoios/base.py`
