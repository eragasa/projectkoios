<!-- Generated from specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationRequest/index.json. -->

# Class DataObjectSchemaGenerationRequest

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationRequest/index.json`](../../../../../../specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationRequest/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationRequest/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.schema.data-object.generation-request`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `5429881f70a147a72891ae3bcb83bf47181b597148ecbdb0d31d5e16ae63fb66`

## Current contract

DataObjectSchemaGenerationRequest is a frozen, slotted DataObjectActionRequest identifying one concrete DataObjectModel dataclass, exact Project Koios HTTPS schema identity, semantic major.minor.patch version, nonempty title, and optional nonempty description. The schema identity must live beneath `/specs/json/`, end in `/schema.json`, contain a version directory matching the declared major version, and contain no query or fragment.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Evidence

- `tests/projectkoios/schema/test__DataObjectSchemaGenerator.py` exercises valid exact identities through the public generator and generated schema assertions.
