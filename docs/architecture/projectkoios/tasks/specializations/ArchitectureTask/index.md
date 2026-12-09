<!-- Generated from specs/json/architecture/projectkoios/tasks/specializations/ArchitectureTask/index.json. -->

# Class ArchitectureTask

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/specializations/ArchitectureTask/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/specializations/ArchitectureTask/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/specializations/ArchitectureTask/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.specializations.architecture-task`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `5b488b2289e6968a0fbaad6977fc195871392629d97bec2e6423edfd1582281e`

## Current contract

ArchitectureTask is exactly a DevelopmentTask whose deliverable writes or revises architecture. It is a frozen, slotted, zero-additional-field specialization and inherits the complete DevelopmentTask constructor, validation, mapping reconstruction, and canonical mapping.

## Boundary

- Architecture meaning is expressed through the inherited objective, inputs, outputs, changes, acceptance, and non-goals.
- The class adds no architecture-content field, phase, review record, repository identity, discriminator, provenance, or wire key.
- Class identity does not authorize architecture acceptance or implementation.

## Navigation

- [Parent module](../index.md)
- [Generic Task](../../base/Task/index.md)
- [DevelopmentTask](../../docs/index/DevelopmentTask/index.md)

## Source and test mapping

- `python/src/projectkoios/tasks/specializations.py`
- `python/test/projectkoios/tasks/specializations/test__TaskSpecializations.py`
