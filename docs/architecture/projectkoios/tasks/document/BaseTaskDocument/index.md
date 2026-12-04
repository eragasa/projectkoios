# Class `BaseTaskDocument`

## Contract

`BaseTaskDocument[TaskT: BaseTask]` extends `BaseDocument` with one declared
`task_id: str`. The generic parameter records the associated task family for
type checking; runtime state retains only the stable identity chosen by the
concrete family.

The boundary deliberately does not define a `task` field. It therefore avoids
embedding a potentially stale task snapshot, does not acquire task execution
authority, and does not imply that loading the document loads executable work.
Concrete task-document families own:

- the exact `task_id` format and validation;
- ordinary document identity, title, author, sections, and bibliography;
- complete JSON reconstruction;
- Markdown and LaTeX projections.

## Test evidence

`tests/projectkoios/tasks/test__BaseTaskDocument.py::test__BaseTaskDocument__keeps_only_a_typed_task_identity`
constructs a frozen concrete task document, verifies its `task_id`, and verifies
that no embedded `task` attribute exists.

## Source mapping

- `src/python/projectkoios/tasks/document.py`

## Navigation

- [Module `document`](../index.md)
- [Tasks package](../../index.md)
