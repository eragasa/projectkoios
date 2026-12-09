<!-- Generated from specs/json/architecture/projectkoios/docs/base/index.json. -->

# Subpackage projectkoios.docs.base

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/base/index.json`](../../../../../specs/json/architecture/projectkoios/docs/base/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/base/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.base`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `18e4fecff37c98e57ae56ef61f09125cc3395959798a1ab49eb87a16ccfb621a`

## Current responsibility

The subpackage supplies thin presentation-neutral classification boundaries for immutable semantic records and semantic documents. It adds no renderer, persistence, extraction, workflow, or publication behavior.

The former rendering-obligated BaseDocument remains a deprecated compatibility boundary only. New complete documents derive through BaseSemanticDocument and the concrete projectkoios.docs.semantic SemanticDocument authority.

## Navigation

- [Base record](record/index.md)
- [Base semantic document](semantic_document/index.md)
- [Deprecated BaseDocument](document/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/docs/base/record.py`
- `python/src/projectkoios/docs/base/semantic_document.py`
- `python/src/projectkoios/docs/base/document.py`
