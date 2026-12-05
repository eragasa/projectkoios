<!-- Generated from specs/json/architecture/projectkoios/docs/configuration/DocumentRenderingContext/index.json. -->

# Class DocumentRenderingContext

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/configuration/DocumentRenderingContext/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/configuration/DocumentRenderingContext/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/configuration/DocumentRenderingContext/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.configuration.document-rendering-context`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `dac05a463fc2f2c957a1d3d3c018cbe2f6d1f25d24b22cf9af683d40e6b00722`

## Current contract

`DocumentRenderingContext` is a frozen, slotted record binding one repository-relative authoritative source path to its derived generated output path and canonical regeneration command. It contains no filesystem action or family semantic state.

## Evidence

- `tests/projectkoios/docs/test__DocumentFamilyConfiguration.py` verifies nested source mirroring and the exact standard command without assuming a checkout location.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/docs/configuration.py`
