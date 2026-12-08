<!-- Generated from specs/json/architecture/projectkoios/policy/docs/index/PolicyDocumentIndex/index.json. -->

# Class PolicyDocumentIndex

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/policy/docs/index/PolicyDocumentIndex/index.json`](../../../../../../../specs/json/architecture/projectkoios/policy/docs/index/PolicyDocumentIndex/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/policy/docs/index/PolicyDocumentIndex/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.policy.docs.index.policy-document-index`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `5e8b209231a884f3f4cac1e9f711d9cd0fbc3ef5b35baac4e16d59eff02b615b`

## Current contract

`PolicyDocumentIndex` is a frozen `BaseDocument[PolicyDocumentSection]` representing one complete authoritative Policy leaf. Direct fields retain schema identity, schema version, policy identity, policy version, status, title, and nonempty recursive sections; `document_id` is the policy identity and optional universal author and bibliography values are absent.

Inherited final typed-record operations use concrete `_mapping()` and `_from_mapping()` implementations to preserve the existing Policy wire schema exactly. `to_md()` and `to_tex()` delegate semantic behavior to universal document components; source bytes, routing, provenance, writing, and checking remain external.

## Inheritance

```text
BaseTypedRecord
  -> BaseDocument[PolicyDocumentSection]
       -> PolicyDocumentIndex

DocumentSection
  -> PolicyDocumentSection
```

## Evidence

- `python/test/projectkoios/policy/docs/test__PolicyDocumentIndex.py` covers inheritance, every supported block type, recursion, exact mapping and JSON round trips, Markdown, and LaTeX.
- `python/test/projectkoios/policy/docs/test__PolicyDocumentRenderer.py` covers byte-current generated mirrors for every configured Policy source.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/policy/docs/index.py`
