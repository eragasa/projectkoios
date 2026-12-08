<!-- Generated from specs/json/architecture/projectkoios/architecture/docs/renderer/ArchitectureDocumentRenderer/index.json. -->

# Class ArchitectureDocumentRenderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/docs/renderer/ArchitectureDocumentRenderer/index.json`](../../../../../../../specs/json/architecture/projectkoios/architecture/docs/renderer/ArchitectureDocumentRenderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/docs/renderer/ArchitectureDocumentRenderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture.docs.renderer.architecture-document-renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7d16ec0d94cf329470f56630b1b5bbcadfaf90458267ee18fba5584ebbbde045`

## Current contract

`ArchitectureDocumentRenderer` consumes an existing `ArchitectureDocumentValidator`, requires the derived output to remain beneath `docs/architecture`, and renders deterministic generated Markdown with authoritative-source provenance, Architecture identity/version/status, and SHA-256 of exact source bytes.

The renderer delegates title, recursive section, and universal block semantics to `ArchitectureDocumentIndex.to_md()`. It adds only generated-file provenance, family identity/version/status metadata, source links and commands, and the SHA-256 of exact authoritative bytes.

## Filesystem boundary

- `write()` creates parent directories and writes exact rendered bytes.
- `check()` accepts only a regular, non-symlinked, byte-identical output.
- The renderer parses no CLI arguments and grants no architecture acceptance or publication authority.

## Evidence

- `python/test/projectkoios/architecture/docs/test__ArchitectureDocumentRenderer.py` verifies every configured Architecture source has its exact generated mirror.
- `ArchitectureDocumentIndex` and universal component tests cover semantic Markdown and LaTeX rendering delegated by this class.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/architecture/docs/renderer.py`
