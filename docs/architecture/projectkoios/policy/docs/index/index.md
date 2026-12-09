<!-- Generated from specs/json/architecture/projectkoios/policy/docs/index/index.json. -->

# Module projectkoios.policy.docs.index

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/index/index.json`](../../../../../../specs/json/architecture/projectkoios/policy/docs/index/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/index/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.index`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `f9b2e3b758d5c9a93395457e25adaf875beb901b3b2a948e18888f833d8a60c7`

## Current responsibility

The module reconstructs authoritative Policy leaf JSON as `BaseDocument` and `DocumentSection` specializations composed from universal components. Shared exact section/block mapping delegates to `StructuredDocumentSectionCodec`; filesystem and generated-file provenance behavior remain external.

## Dependency flow

```mermaid
flowchart TD
    JSON[Policy leaf JSON] --> PD[PolicyDocumentIndex]
    PD --> PS[PolicyDocumentSection]
    PS --> CODEC[StructuredDocumentSectionCodec]
    CODEC --> UC[Universal document components]
    PD --> MD[Semantic Markdown and LaTeX]
```

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `PolicyDocumentSection` | Specialize `DocumentSection` while delegating the shared exact block wire shape to a collaborator. |
| `PolicyDocumentIndex` | Specialize `BaseDocument`, retain direct Policy fields, and provide typed JSON plus semantic Markdown and LaTeX. |

## Navigation

- [`PolicyDocumentSection`](PolicyDocumentSection/index.md)
- [`PolicyDocumentIndex`](PolicyDocumentIndex/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/policy/docs/index.py`
