<!-- Generated from specs/json/architecture/projectkoios/json_schema/data_object/DataObjectSchemaGenerationRequest/index.json. -->

# Class DataObjectSchemaGenerationRequest

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/json_schema/data_object/DataObjectSchemaGenerationRequest/index.json`](../../../../../../specs/json/architecture/projectkoios/json_schema/data_object/DataObjectSchemaGenerationRequest/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/json_schema/data_object/DataObjectSchemaGenerationRequest/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.json-schema.data-object.generation-request`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `058afea4b823ef94dec588bcb929d4a53ca381fe6059b7eb4949e3768f6bb118`

## Current contract

DataObjectSchemaGenerationRequest is a frozen, slotted DataObjectActionRequest identifying one concrete DataObjectModel dataclass, exact Project Koios HTTPS schema identity, canonical semantic major.minor.patch version without leading zeroes, nonempty title, and optional nonempty description. The schema identity must live beneath `/specs/json/`, end in `/schema.json`, contain a version directory matching the declared major version, and contain no query or fragment.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Evidence

- `python/test/projectkoios/json_schema/test__DataObjectSchemaGenerator.py` exercises valid exact identities through the public generator and generated schema assertions.
