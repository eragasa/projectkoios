<!-- Generated from specs/json/architecture/projectkoios/docs/link_roots/schematics/index.json. -->

# Named document links — schematics

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/link_roots/schematics/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/link_roots/schematics/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/link_roots/schematics/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.link-roots.schematics`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `d1715d79e1d3d36c096ec9022612593efdea4940179b9021b006612a28b7a8ca`

## From named destination to a portable link

```mermaid
flowchart LR
    Config[Document-family configuration] --> Roots[DocumentLinkRoots]
    Authored[Document Markdown] --> Renderer[Architecture, Policy, or Tasks renderer]
    Roots --> Renderer
    Renderer --> Validate[Check named destination and containment]
    Validate --> Out[Markdown with relative file link]
```

See the [module index](../index.md) and [implementation](../implementation/index.md).
