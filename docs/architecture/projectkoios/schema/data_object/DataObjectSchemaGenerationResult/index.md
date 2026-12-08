<!-- Generated from specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationResult/index.json. -->

# Class DataObjectSchemaGenerationResult

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationResult/index.json`](../../../../../../specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationResult/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationResult/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.schema.data-object.generation-result`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `992ae0ea5120c68b37b89e73a76a251851e74a459e8d3883ca2df7c82d9812f6`

## Current contract

DataObjectSchemaGenerationResult is a frozen, slotted DataObjectActionResult containing the exact DataObjectSchemaGenerationRequest and nonempty canonical schema bytes. Bytes use UTF-8 JSON, sorted object keys, two-space indentation, finite numbers, and one terminal newline. The result performs no filesystem write or schema validation.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Evidence

- `tests/projectkoios/schema/test__DataObjectSchemaGenerator.py` compares exact repeated result bytes and parses them through Draft 2020-12 validation.
