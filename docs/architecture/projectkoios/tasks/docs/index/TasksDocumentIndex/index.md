<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentIndex/index.json. -->

# Class TasksDocumentIndex

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentIndex/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentIndex/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentIndex/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index.tasks-document-index`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `bc74bb4eac0be84badf71f1ec2f529c5eeeb016509c85350dc5c7f95c687dbf2`

## Current contract

`TasksDocumentIndex` is a frozen `BaseDocument[TasksDocumentSection]` representing one complete authoritative Tasks source. It preserves the existing wire fields while owning document-local identity uniqueness, source-binding resolution, rooted decomposition, direct prerequisite validation, and a derived universal semantic section tree.

Inherited final typed-record operations use concrete `_mapping()` and `_from_mapping()` implementations for exact JSON reconstruction. `to_md()` and `to_tex()` render the derived sections; exact source bytes, source-material file checking, provenance, containment, writing, and byte-current checks remain external.

## Inheritance

```text
BaseTypedRecord
  -> BaseDocument[TasksDocumentSection]
       -> TasksDocumentIndex

DocumentSection
  -> TasksDocumentSection
```

## Wire and semantic boundaries

- The Tasks JSON schema remains unchanged and does not gain a `sections` member.
- `sections` is an immutable semantic view derived after task-specific validation.
- Task IDs remain unique within one document; a complete reference is `document_id#task_id`.
- Decomposition means contribution, dependency means direct output-to-input prerequisite, and neither relation authorizes execution.
- Array and section order are presentation order only.

## Evidence

- `tests/projectkoios/tasks/docs/test__TasksDocumentIndex.py` covers inheritance, exact mapping and JSON round trips, semantic sections, Markdown, LaTeX, identity, decomposition, dependency, and fixture invariants.
- `tests/projectkoios/tasks/docs/test__TasksDocumentRenderer.py` covers byte-current generated mirrors for every configured Tasks source.

## Navigation

- [Module](../index.md)
- [`TasksDocumentSection`](../TasksDocumentSection/index.md)
- [Package](../../index.md)

## Source mapping

- `src/python/projectkoios/tasks/docs/index.py`
