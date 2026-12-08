<!-- Generated from specs/json/architecture/projectkoios/json_schema/data_object/DataObjectSchemaGenerationResult/index.json. -->

# Class DataObjectSchemaGenerationResult

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/json_schema/data_object/DataObjectSchemaGenerationResult/index.json`](../../../../../../specs/json/architecture/projectkoios/json_schema/data_object/DataObjectSchemaGenerationResult/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/json_schema/data_object/DataObjectSchemaGenerationResult/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.json-schema.data-object.generation-result`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `375618aa26c6c22164dd6556ed158693c6251a3cf6836c74fea5d276eb17206a`

## Current contract

DataObjectSchemaGenerationResult is a frozen, slotted DataObjectActionResult containing the exact DataObjectSchemaGenerationRequest and canonical schema bytes. Construction rejects invalid UTF-8 JSON, non-object roots, noncanonical bytes, request identity or annotation mismatches, invalid Draft 2020-12 schemas, and bytes that do not exactly match the authoritative DataObject model. Valid bytes use sorted object keys, two-space indentation, finite numbers, and one terminal newline. The result performs no filesystem write.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Evidence

- `python/test/projectkoios/json_schema/test__DataObjectSchemaGenerator.py` compares exact repeated result bytes and parses them through Draft 2020-12 validation.
