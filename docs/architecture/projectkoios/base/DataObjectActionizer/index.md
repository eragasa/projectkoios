<!-- Generated from specs/json/architecture/projectkoios/base/DataObjectActionizer/index.json. -->

# Class DataObjectActionizer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/base/DataObjectActionizer/index.json`](../../../../../specs/json/architecture/projectkoios/base/DataObjectActionizer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/base/DataObjectActionizer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.base.data-object-actionizer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `96a5059318e2d4adbc96d98985def67167d5bd2c12cff239966f23a2a07e39fc`

## Current contract

`DataObjectActionizer[RequestT, ResultT]` is the separate function-like abstract boundary for one data-object action. Its keyword-only `action(request=...)` operation accepts one typed `DataObjectActionRequest` and returns one typed `DataObjectActionResult`.

The actionizer is not a `DataObject` and holds no represented-state classification. Concrete Composer, Processor, Reconciler, Executor, Validator, Detector, Projector, Coordinator, Assembler, Recognizer, Checker, Ingester, and similar semantic agent names remain valid; the base name does not require an `Actionizer` suffix.

## Boundary

- The abstract class owns no dependency container, retry policy, scheduler, persistence, or side-effect authorization.
- A concrete actionizer owns the action and its private action-specific helpers; shared behavior moves to a narrowly named collaborator rather than module helper functions.
- Request and result type bounds preserve the explicit `DataObjectActionRequest → DataObjectActionizer → DataObjectActionResult` flow.

## Evidence

- `python/test/projectkoios/base/test__DataObjectActionizer.py` verifies that the class is abstract, is not a `DataObject`, and maps a concrete typed request to a concrete typed result.

## Navigation

- [Module](../index.md)
- [Parent package](../../index.md)

## Source mapping

- `python/src/projectkoios/base.py`
