<!-- Generated from specs/json/architecture/projectkoios/docs/link_roots/DocumentLinkRoots/schematics/index.json. -->

# DocumentLinkRoots — schematics

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/link_roots/DocumentLinkRoots/schematics/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/link_roots/DocumentLinkRoots/schematics/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/link_roots/DocumentLinkRoots/schematics/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.link-roots.document-link-roots.schematics`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9e265950b242de8a7bdc31a341bc17875b47e66506e13f55b1e0146f413e11b1`

## Resolve one destination

```mermaid
flowchart LR
    Named[Named target] --> Root[Find configured directory]
    Root --> Check[Check path and file containment]
    Check --> Output[Relative link with original fragment]
    Check --> Fail[Reject invalid or missing file]
```

See the [class index](../index.md) and [implementation](../implementation/index.md).
