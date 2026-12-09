<!-- Generated from specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyConfiguration/index.json. -->

# Class DocumentFamilyConfiguration

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyConfiguration/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyConfiguration/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/configuration/DocumentFamilyConfiguration/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.configuration.document-family-configuration`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `35fb6f5e9bec2dd188eacb173339f9d7fa175f0c8db5f5fd1cfa88d218e92526`

## Current contract

`DocumentFamilyConfiguration` is a frozen, slotted record owning the complete nonempty family inventory. Family names are unique, `require()` performs exact enum lookup, and `from_mapping()` reconstructs schema version 1 from the exact top-level configuration shape.

## Evidence

- `python/test/projectkoios/docs/test__DocumentFamilyConfiguration.py` verifies all three configured names, exact lookup, and Tasks type/schema identity.
- `tests/conftest.py` validates and reconstructs the repository configuration for shared test fixtures.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/configuration.py`
- `specs/json/document-families/configuration.json`
