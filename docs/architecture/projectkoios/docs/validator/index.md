<!-- Generated from specs/json/architecture/projectkoios/docs/validator/index.json. -->

# Module projectkoios.docs.validator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/validator/index.json`](../../../../../specs/json/architecture/projectkoios/docs/validator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/validator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `48f6395d67d2e341466235bd06c4340174dccb780b001df070f207f03bcac728`

## Current responsibility

The module owns strict bounded loading of one authoritative JSON object and its pinned local Draft 2020-12 schema. It rejects unsafe paths, oversized inputs, duplicate members, nonstandard numeric constants, non-object roots, invalid schemas, and nonconforming documents while retaining exact source bytes.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `MAX_INPUT_BYTES` | One-million-byte maximum for every loaded source or schema input. |
| `JsonObject` | String-keyed parsed JSON object alias used by family validators. |
| `ValidatedJsonDocument` | Correlated validated object and exact authoritative bytes. |
| `JsonDocumentValidator` | Pinned-schema validation action for one source path. |

## Family consumption

Architecture, Policy, and Tasks validators compose this shared action and then apply their own semantic reconstruction or rendering boundaries. The shared validator does not infer a family type or mutate parsed values.

## Navigation

- [`ValidatedJsonDocument`](ValidatedJsonDocument/index.md)
- [`JsonDocumentValidator`](JsonDocumentValidator/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/docs/validator.py`
