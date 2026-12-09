<!-- Generated from specs/json/architecture/projectkoios/docs/link_roots/index.json. -->

# Named roots for document links

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/link_roots/index.json`](../../../../../specs/json/architecture/projectkoios/docs/link_roots/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/link_roots/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.link-roots`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `e8f7a22381b183770917ebee09fc8a2eaf0979220a25d8204e15f4d8003f31ec`

## Authoring and rendering

`link_roots` is an optional mapping in document-family configuration. Keys are short lowercase names; values are directory paths relative to the checkout. Authors can refer to a file under a named root using an inline Markdown link whose target is `repo:<root>/<path>` and may end in `#anchor`. Architecture, Policy, and Tasks renderers turn those destinations into relative links from the generated Markdown file.

The shared renderer checks that both the root and the target remain contained and that the target file exists. It preserves the optional anchor, not its validity. Existing links, inline code, and fenced code are not rewritten. The syntax is limited to one-line inline links; images and reference-style links are not part of this contract.

## Source and navigation

- [Source](../../../../../python/src/projectkoios/docs/link_roots.py)
- [Document-family configuration](../configuration/index.md)
- [Schematics](schematics/index.md)
- [Implementation](implementation/index.md)
- [DocumentLinkRoots](DocumentLinkRoots/index.md)
