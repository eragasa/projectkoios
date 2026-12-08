<!-- Generated from specs/json/architecture/projectkoios/docs/base/document/BaseDocument/index.json. -->

# Class BaseDocument

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/base/document/BaseDocument/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/base/document/BaseDocument/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/base/document/BaseDocument/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.base.document.base-document`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9a3bb4441ab39099e35988b05d7feaa9c8eb7d0a93e278402a7ee9a737310975`

## Current contract

`BaseDocument[SectionT: DocumentSection]` is the specialization-only abstract document boundary. Concrete Architecture, Policy, Tasks, and other document classes specialize `SectionT` while retaining direct document fields, shared final typed-record JSON reconstruction, and abstract Markdown and LaTeX operations.

`BaseDocument` inherits `BaseTypedRecord`; concrete document classes own exact `_mapping()` and `_from_mapping()` behavior rather than overriding the final JSON pipeline. Universal components do not imply mandatory presence. `author` and `bibliography` may be `None`, and `sections` may be empty where the concrete family permits it. Absence uses `None` or an empty immutable tuple rather than placeholder values.

## Evidence

- `python/test/projectkoios/docs/test__BaseDocument.py` verifies generic section specialization, complete reconstruction, both text outputs, and direct optional-component absence.
- `python/test/projectkoios/docs/test__DocumentCollection.py` verifies stable document identities through the base boundary.

## Navigation

- [Module](../index.md)
- [Base package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/base/document.py`
