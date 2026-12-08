<!-- Generated from specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationRequest/index.json. -->

# Class DataObjectSchemaGenerationRequest

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationRequest/index.json`](../../../../../../specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationRequest/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/schema/data_object/DataObjectSchemaGenerationRequest/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.schema.data-object.generation-request`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `f8ce745967026be955e351adf24277d13391b34d9a9c81e69392afd4fd6f269c`

## Current contract

DataObjectSchemaGenerationRequest is a frozen, slotted DataObjectActionRequest identifying one concrete DataObjectModel dataclass, exact Project Koios HTTPS schema identity, canonical semantic major.minor.patch version without leading zeroes, nonempty title, and optional nonempty description. The schema identity must live beneath `/specs/json/`, end in `/schema.json`, contain a version directory matching the declared major version, and contain no query or fragment.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Evidence

- `tests/projectkoios/schema/test__DataObjectSchemaGenerator.py` exercises valid exact identities through the public generator and generated schema assertions.
