<!-- Generated from specs/json/architecture/projectkoios/tasks/specializations/ImplementationTask/index.json. -->

# Class ImplementationTask

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/specializations/ImplementationTask/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/specializations/ImplementationTask/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/specializations/ImplementationTask/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.specializations.implementation-task`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `744650bcaf2fe03c2e329e85539c6a80c10d73898a7a968340eb92896496f4f6`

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

- `python/src/projectkoios/tasks/specializations.py`
- `python/test/projectkoios/tasks/specializations/test__TaskSpecializations.py`
