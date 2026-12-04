# Subpackage `projectkoios.tasks`

## Current responsibility

The subpackage defines immutable semantic task records and task-document
associations. A task owns its complete canonical JSON reconstruction contract
but does not perform work, authorize side effects, establish readiness, or own
persistence.

`projectkoios.tasks` is not a control-plane or workflow runtime. Coordination
belongs under `projectkoios.control`; future execution semantics belong under
`projectkoios.workflow`. Package initializers do not aggregate or re-export task
classes.

## Public symbol map

| Public symbol | Implementation behavior and invariants |
| --- | --- |
| `BaseTask` | Abstract `DataObjectModel` requiring concrete immutable task families to implement complete `to_json()` and `from_json()` reconstruction. Concrete classes own fields, schema identity, field validation, and correlated invariants. Canonical output ends in one newline. |
| `BaseTaskDocument[TaskT]` | Abstract `BaseDocument` specialization declaring one `task_id` associated with the bounded `BaseTask` family. It stores identity only and deliberately does not embed a task object. |

## Ownership boundary

```text
BaseTask
  -> semantic task state
  -> complete canonical reconstruction
  -/> execution
  -/> side-effect authorization
  -/> persistence

BaseTaskDocument[TaskT]
  -> ordinary BaseDocument contract
  -> task_id association
  -/> embedded TaskT instance
  -/> task execution authority
```

The `TaskT` parameter preserves the task-family relationship for type checking.
Runtime state remains the stable task identity selected by the concrete
task-document family. The base does not validate a universal identity format;
that invariant belongs to the concrete family.

## Test evidence

| Test | Covered contracts |
| --- | --- |
| `tests/projectkoios/tasks/test__BaseTask.py::test__BaseTask__supports_object_owned_json_round_trip` | Concrete task-owned JSON mapping and complete round trip. |
| `tests/projectkoios/tasks/test__BaseTaskDocument.py::test__BaseTaskDocument__keeps_only_a_typed_task_identity` | `BaseDocument` specialization, retained `task_id`, and absence of an embedded `task` object. |

## Navigation

- [Module `base`](base/index.md)
- [Module `document`](document/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/tasks/__init__.py`
- `src/python/projectkoios/tasks/base.py`
- `src/python/projectkoios/tasks/document.py`
