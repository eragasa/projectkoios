<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/index.json. -->

# Subpackage projectkoios.docs.renderers

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/index.json`](../../../../../specs/json/architecture/projectkoios/docs/renderers/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `08ea3f86435272da6f39ea05e0245f197071cc5469719b803ac480c290fe5023`

## Current responsibility

The subpackage retains presentation implementations in the projectkoios distribution while keeping them outside the semantic record algebra. Renderers consume authoritative SemanticDocument v1 or SemanticDocumentV2 values and derive deterministic presentation text without mutating, reconstructing, accepting, publishing, extracting, or laying out source state.

Markdown and LaTeX are the bounded current targets. V1 DisplayMath presentation remains exact. V2 TaggedDisplayMath presentation consumes explicit environment, row, tag, label, and suppression state without parsing expressions or generating unrepresented numbering. Existing projectkoios.docs.md, projectkoios.docs.latex, family document renderers, and rendering methods remain deprecated compatibility surfaces and are not removed by this migration.

## Dependency boundary

```mermaid
flowchart TD
    S1[SemanticDocument v1] --> R[docs.renderers]
    S2[SemanticDocumentV2] --> R
    R --> MD[Markdown text]
    R --> TEX[Standalone LaTeX text]
    R -.- NO[No extraction layout persistence acceptance publication or PDF effects]
    OLD[Deprecated renderer paths] -. compatibility .-> R
```

## Navigation

- [Renderer boundary](base/index.md)
- [Renderer target enum](target/index.md)
- [Markdown renderer](markdown/index.md)
- [LaTeX renderer](latex/index.md)
- [Parent package](../index.md)

## Evidence

- `python/test/projectkoios/docs/renderers/test__document_renderers.py` asserts independent exact v1 and v2 Markdown and LaTeX bytes, target identities, source immutability, canonical tagged-display fencing, explicit starred LaTeX numbering, safe ordinary Markdown fencing, and fail-closed LaTeX verbatim handling.

## Source mapping

- `python/src/projectkoios/docs/renderers/`
