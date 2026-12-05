<!-- Generated from specs/json/architecture/projectkoios/base/DataObjectActionRequest/index.json. -->

# Class DataObjectActionRequest

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/base/DataObjectActionRequest/index.json`](../../../../../specs/json/architecture/projectkoios/base/DataObjectActionRequest/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/base/DataObjectActionRequest/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.base.data-object-action-request`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `bdac2017ccfab04d201fe0e8f9767d248f2af7cca69f37969b48065d6de61a3a`

## Current contract

`DataObjectActionRequest` is the abstract immutable input classification for one data-object action. It inherits `DataObjectModel`; a concrete request record identifies the complete typed inputs required by its paired operation.

## Boundary

- The request carries represented input values and parameters, not hidden runtime dependencies.
- Stores, clocks, clients, and similar operational collaborators remain explicit dependencies of the concrete actionizer rather than request state unless they are themselves represented domain input.
- The boundary does not authorize execution or imply workflow scheduling.

## Evidence

- `tests/projectkoios/base/test__DataObjectActionRequest.py` verifies the exact inheritance from `DataObjectModel` and one concrete frozen request.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `src/python/projectkoios/base.py`
