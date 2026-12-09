<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentIndex/index.json. -->

# Class TasksDocumentIndex

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentIndex/index.json`](../../../../../../../specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentIndex/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index/TasksDocumentIndex/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.index.tasks-document-index`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `e09fd8f8c821c32dbf8b6a067f34acc3b3a99b4089a9d0e3659c6ab03e0e35ef`

## Current contract

`TasksDocumentIndex` is a frozen `BaseDocument[TasksDocumentSection]` representing one complete authoritative Tasks source. It preserves the existing wire fields while owning document-local identity uniqueness, source-binding resolution, rooted decomposition, direct prerequisite validation, and a derived universal semantic section tree.

Python inherits final typed-record dictionary and JSON operations over concrete `_mapping()` and public `from_mapping()` implementations. TypeScript inherits the corresponding fromDict(), toDict(), fromJson(), and toJson() pipeline over its fromMapping() and protected mapping() hooks. Python `to_md()` and `to_tex()` render derived sections; exact source bytes, source-material file checking, provenance, containment, writing, and byte-current checks remain external.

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

- `python/test/projectkoios/tasks/docs/test__TasksDocumentIndex.py` covers inheritance, exact mapping and JSON round trips, semantic sections, Markdown, LaTeX, identity, decomposition, dependency, and fixture invariants.
- `python/test/projectkoios/tasks/docs/test__TasksDocumentRenderer.py` covers byte-current generated mirrors for every configured Tasks source.

## Navigation

- [Module](../index.md)
- [`TasksDocumentSection`](../TasksDocumentSection/index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/tasks/docs/index.py`
- `typescript/src/projectkoios/tasks/docs/index.ts`

## TypeScript source mirror

The TypeScript class preserves exact Tasks JSON fields, source binding resolution, endpoint uniqueness, rooted minimum-two-child decomposition, direct dependency evidence, reachability, and acyclicity. Python-only semantic sections and rendering are intentionally excluded.

- `typescript/src/projectkoios/tasks/docs/index.ts`
- `typescript/tests/projectkoios/tasks/docs/task_records.test.ts`
- `typescript/tests/projectkoios/tasks/docs/tasks_document_index.test.ts` verifies mapping, dictionary, and canonical-JSON round trips
- `fixtures/tasks/`
