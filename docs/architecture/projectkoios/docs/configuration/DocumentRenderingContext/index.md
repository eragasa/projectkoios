<!-- Generated from specs/json/architecture/projectkoios/docs/configuration/DocumentRenderingContext/index.json. -->

# Class DocumentRenderingContext

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/configuration/DocumentRenderingContext/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/configuration/DocumentRenderingContext/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/configuration/DocumentRenderingContext/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.configuration.document-rendering-context`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `5ae0279f3c8a762ca7561d3b3d27932c7bc6d5cf8b4967f445fdc4c0b2053584`

## Current contract

`DocumentRenderingContext` is a frozen, slotted record binding one repository-relative authoritative source path to its derived generated output path and canonical regeneration command. It contains no filesystem action or family semantic state.

## Evidence

- `python/test/projectkoios/docs/test__DocumentFamilyConfiguration.py` verifies nested source mirroring and the exact standard command without assuming a checkout location.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/configuration.py`
