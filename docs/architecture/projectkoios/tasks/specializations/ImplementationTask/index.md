<!-- Generated from specs/json/architecture/projectkoios/tasks/specializations/ImplementationTask/index.json. -->

# Class ImplementationTask

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/specializations/ImplementationTask/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/specializations/ImplementationTask/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/specializations/ImplementationTask/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.specializations.implementation-task`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `ab25b4fe864101b66829dd93c1c2adec850c63b928f69a887339d7dc3c2ad6c9`

## Current contract

ImplementationTask is exactly a DevelopmentTask whose deliverable implements reviewed architecture or source behavior. It is a frozen, slotted, zero-additional-field specialization and inherits the complete DevelopmentTask constructor, validation, mapping reconstruction, and canonical mapping.

## Boundary

- Implementation meaning is expressed through the inherited objective, inputs, outputs, changes, acceptance, and non-goals.
- The class adds no implementation-content field, phase, review record, repository identity, discriminator, provenance, or wire key.
- Class identity does not execute work or authorize side effects.

## Navigation

- [Parent module](../index.md)
- [Generic Task](../../base/Task/index.md)
- [DevelopmentTask](../../docs/index/DevelopmentTask/index.md)

## Source and test mapping

- `src/python/projectkoios/tasks/specializations.py`
- `tests/projectkoios/tasks/specializations/test__TaskSpecializations.py`
