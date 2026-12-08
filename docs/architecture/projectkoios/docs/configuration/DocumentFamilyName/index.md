<!-- Generated from specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyName/index.json. -->

# Class DocumentFamilyName

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyName/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyName/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyName/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.configuration.document-family-name`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `899c1a64332f00b9fbbb089b4d6992a00f8b9997ac4d0740e032ed0400078436`

## Current contract

`DocumentFamilyName` is a closed `StrWireEnum` containing exactly the operator-facing names `Architecture`, `Policy`, and `Tasks`. These exact values appear in configuration lookup and the unified rendering command.

## Evidence

- `python/test/projectkoios/docs/test__DocumentFamilyConfiguration.py` verifies the complete ordered family inventory and exact lookup.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/configuration.py`
