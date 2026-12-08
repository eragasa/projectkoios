<!-- Generated from specs/json/architecture/projectkoios/docs/lists/bulleted/BulletedList/index.json. -->

# Class BulletedList

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/lists/bulleted/BulletedList/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/lists/bulleted/BulletedList/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/lists/bulleted/BulletedList/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.lists.bulleted.bulleted-list`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `59f834085467974ab7babaaed611aaec3ce1d0c45d6d68340c0517aad5deee5e`

## Current contract

`BulletedList` specializes `DocumentList` for non-ordinal grouping. Stable item order supports deterministic output but does not assert rank, priority, dependency, or execution order. Markdown uses bullet markers and LaTeX uses `itemize`.

## Evidence

- `python/test/projectkoios/docs/test__BulletedList.py` covers inheritance, validation, Markdown, LaTeX, multiline indentation, and citation-style rejection.

## Source mapping

- `python/src/projectkoios/docs/lists/bulleted.py`
