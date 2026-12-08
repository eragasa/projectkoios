<!-- Generated from specs/json/architecture/projectkoios/json_schema/data_object/index.json. -->

# Module projectkoios.json_schema.data_object

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/json_schema/data_object/index.json`](../../../../../specs/json/architecture/projectkoios/json_schema/data_object/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/json_schema/data_object/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.json-schema.data-object`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `b11e3b74c39edb1a1a7a214481de10f018e978fb58498fb49b1fe539678b61f6`

## Public contract map

| Symbol | Responsibility |
| --- | --- |
| `DataObjectSchemaGenerationRequest` | Exact root model, canonical schema identity, semantic contract version, title, and optional description. |
| `DataObjectSchemaGenerationResult` | Immutable request and canonical generated UTF-8 schema bytes. |
| `DataObjectSchemaGenerator` | Stateless actionizer that reflects only the supported dataclass and annotation contract. |
| `JSON_SCHEMA_CONSTRAINTS` | Public dataclass field-metadata key for field-level JSON Schema constraints. |
| `JSON_SCHEMA_ITEM_CONSTRAINTS` | Public dataclass field-metadata key for homogeneous array item constraints. |

## Generation flow

```text
DataObjectSchemaGenerationRequest
  -> DataObjectSchemaGenerator.action()
  -> closed dataclass definition graph
  -> sorted schema definitions
  -> canonical Draft 2020-12 UTF-8 bytes
  -> DataObjectSchemaGenerationResult
```

The result includes the exact request so identity and version remain correlated with the bytes. A custom `x-projectkoios-contract-version` annotation records the exact semantic version while the standard identity keyword carries the canonical versioned schema identity.

## Navigation

- [Generation request](DataObjectSchemaGenerationRequest/index.md)
- [Generation result](DataObjectSchemaGenerationResult/index.md)
- [Generator](DataObjectSchemaGenerator/index.md)
- [Package](../index.md)

## Source mapping

- `python/src/projectkoios/json_schema/data_object.py`
