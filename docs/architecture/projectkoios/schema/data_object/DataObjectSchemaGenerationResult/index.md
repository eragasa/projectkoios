<!-- Generated from specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationResult/index.json. -->

# Class DataObjectSchemaGenerationResult

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationResult/index.json`](../../../../../../specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationResult/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationResult/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.schema.data-object.generation-result`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `43a23c1051cda3336a05e4020bc60bb6886154935c9400e6f96bcc81c76a1df1`

## Current contract

DataObjectSchemaGenerationResult is a frozen, slotted DataObjectActionResult containing the exact DataObjectSchemaGenerationRequest and canonical schema bytes. Construction rejects invalid UTF-8 JSON, non-object roots, noncanonical bytes, request identity or annotation mismatches, invalid Draft 2020-12 schemas, and bytes that do not exactly match the authoritative DataObject model. Valid bytes use sorted object keys, two-space indentation, finite numbers, and one terminal newline. The result performs no filesystem write.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Evidence

- `tests/projectkoios/schema/test__DataObjectSchemaGenerator.py` compares exact repeated result bytes and parses them through Draft 2020-12 validation.
