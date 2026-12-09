<!-- Generated from specs/json/architecture/projectkoios/architecture/docs/validator/ArchitectureDocumentValidator/index.json. -->

# Class ArchitectureDocumentValidator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/docs/validator/ArchitectureDocumentValidator/index.json`](../../../../../../../specs/json/architecture/projectkoios/architecture/docs/validator/ArchitectureDocumentValidator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/docs/validator/ArchitectureDocumentValidator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture.docs.validator.architecture-document-validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `927ee9f24a233ad158b4dbcea2b47a64d3192cd4439688ab349e2efa46819ad5`

## Current contract

`ArchitectureDocumentValidator` requires a configured Architecture `DocumentFamily`, derives the selected source's rendering context, and delegates bounded parsing, schema checking, source validation, and exact-byte retention to `JsonDocumentValidator`. It rejects families with another document type.

After the Architecture schema closes identity, status, recursive section, and block shapes, the validator reconstructs `ArchitectureDocumentIndex` and its `ArchitectureDocumentSection` values. Reconstruction grants no architecture acceptance authority and never replaces exact source bytes.

## Evidence

- `python/test/projectkoios/architecture/docs/test__ArchitectureDocumentValidator.py` covers exact evidence/context correlation, wrong-family rejection, and duplicate-member rejection.
- `python/test/projectkoios/architecture/docs/test__ArchitectureDocumentRenderer.py` exercises successful validation for every maintained Architecture source.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/architecture/docs/validator.py`
