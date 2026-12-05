<!-- Generated from specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyName/index.json. -->

# Class DocumentFamilyName

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyName/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyName/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyName/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.configuration.document-family-name`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `07de09246a04bd66a23f1191e22a085f6063a88ed311800dbdc786df0b7ce89c`

## Current contract

`DocumentFamilyName` is a closed `StrWireEnum` containing exactly the operator-facing names `Architecture`, `Policy`, and `Tasks`. These exact values appear in configuration lookup and the unified rendering command.

## Evidence

- `tests/projectkoios/docs/test__DocumentFamilyConfiguration.py` verifies the complete ordered family inventory and exact lookup.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/configuration.py`
