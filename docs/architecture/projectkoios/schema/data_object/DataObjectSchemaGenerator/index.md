<!-- Generated from specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerator/index.json. -->

# Class DataObjectSchemaGenerator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerator/index.json`](../../../../../../specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.schema.data-object.generator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `025401ea877d01bfb8918a9b247e54021d7998aacf58d4a2336d37acd1c496eb`

## Current contract

DataObjectSchemaGenerator is a stateless DataObjectActionizer. Its action method builds a closed Draft 2020-12 definition graph from initialized dataclass fields, resolves annotations with standard typing introspection, applies validated field metadata, sorts definition names, and returns canonical bytes. It imports no Pydantic or Ajv behavior and performs no network or filesystem access.

Nested record names use Python class names. A collision between different model types fails closed. Recursive references to an active model resolve to its definition reference. Unsupported mappings, sets, Any, custom serializers, and metadata that overrides structural schema keywords fail rather than widening the contract.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Evidence

- `tests/projectkoios/schema/test__DataObjectSchemaGenerator.py` covers supported shapes, exact bytes, closed objects, constraints, enums, null, invalid values, unsupported annotations, and prohibited structural overrides.
- `tests/projectkoios/tasks/docs/test__development_task_schema.py` proves the generated Task record artifact is byte-current and validates representative canonical values.
- `tests/tools/test__DataObjectSchemaGenerationCommand.py` covers write, current-check, and stale-check command outcomes.
