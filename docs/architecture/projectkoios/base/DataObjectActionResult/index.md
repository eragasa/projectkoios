<!-- Generated from specs/json/architecture/projectkoios/base/DataObjectActionResult/index.json. -->

# Class DataObjectActionResult

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/base/DataObjectActionResult/index.json`](../../../../../specs/json/architecture/projectkoios/base/DataObjectActionResult/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/base/DataObjectActionResult/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.base.data-object-action-result`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `fe77f0617c3dae6cef237b00f5b72632b20a6fc664da78aac55bc520e9e9b4dd`

## Current contract

`DataObjectActionResult` is the abstract immutable result classification for one data-object action. It inherits `DataObjectModel`; a concrete result record represents the complete typed value returned by its paired operation.

## Boundary

- Results are explicit represented values rather than mutation status hidden on an actionizer.
- The classification does not itself prescribe success/error encoding, persistence, transport, or workflow semantics.
- A workflow-specific result remains a separate semantic type unless it is also exactly the result of a data-object action.

## Evidence

- `tests/projectkoios/base/test__DataObjectActionResult.py` verifies the exact inheritance from `DataObjectModel` and one concrete frozen result.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `src/python/projectkoios/base.py`
