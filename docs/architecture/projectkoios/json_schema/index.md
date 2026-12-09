<!-- Generated from specs/json/architecture/projectkoios/json_schema/index.json. -->

# Subpackage projectkoios.json_schema

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/json_schema/index.json`](../../../../specs/json/architecture/projectkoios/json_schema/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/json_schema/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.json-schema`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9359ea6ff964a55ea84c0f0903f30a02858f39ad5b43c6adc3f59e9e426d0321`

## Current responsibility

The subpackage owns deterministic Draft 2020-12 JSON Schema generation from concrete frozen DataObjectModel dataclasses. Python annotations define structural shape; dataclass field metadata narrows fields through the public `json_schema` and `json_schema_items` keys. Generated schemas are artifacts owned by their domain beneath `specs/json`, not hand-maintained parallel models.

The package does not add schema, serialization, persistence, registry, or validation behavior to DataObjectModel. It does not resolve remote references, infer arbitrary custom encodings, or perform cross-record semantic validation.

## Supported model contract

- Concrete DataObjectModel dataclasses become closed object definitions with all initialized fields required.
- Supported annotations are nested DataObjectModel records, string, integer, number, Boolean, null, homogeneous lists and tuples, fixed tuples, unions, Literal values, and scalar-valued Enum classes.
- Definitions use class names, reject collisions, and are emitted in deterministic sorted order.
- Field metadata may add JSON-compatible validation annotations and constraints but may not replace annotation-owned structural keywords.
- Unsupported annotations and invalid metadata fail closed.

## Artifact commands

```bash
python3.14 -m tools.generate_data_object_schemas --write
python3.14 -m tools.generate_data_object_schemas --check
```

The command owns the bounded repository artifact inventory. Write mode emits canonical UTF-8 JSON with sorted keys, two-space indentation, finite numbers, and one terminal newline. Check mode regenerates in memory and returns a nonzero exit code for missing or stale bytes.

## Navigation

- [DataObject schema generation module](data_object/index.md)
- [Parent package](../index.md)

## Source and evidence mapping

- `python/src/projectkoios/json_schema/__init__.py`
- `python/src/projectkoios/json_schema/data_object.py`
- `tools/generate_data_object_schemas.py`
- `python/test/projectkoios/json_schema/`
- `python/test/tools/test__DataObjectSchemaGenerationCommand.py`
