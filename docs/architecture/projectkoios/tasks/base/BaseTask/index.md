# Class `BaseTask`

## Contract

`BaseTask` is an abstract `DataObjectModel` with no prescribed common fields.
Concrete immutable task records implement:

| Method | Obligation |
| --- | --- |
| `to_json()` | Serialize the complete task state to canonical UTF-8 JSON bytes ending in exactly one newline. |
| `from_json(wire)` | Validate JSON syntax, schema and field identity, runtime field types, and semantic invariants before reconstructing the concrete task. |

The object that owns a concrete task schema also owns both directions of its
serialization. The base supplies no default fields, schema inference, or partial
reconstruction.

A task represents semantic state and invariants. It does not execute the
represented work, establish readiness, authorize an external effect, or own
filesystem persistence. Those behaviors require separate action or workflow
boundaries.

## Test evidence

`tests/projectkoios/tasks/test__BaseTask.py::test__BaseTask__supports_object_owned_json_round_trip`
constructs a frozen concrete task, verifies its canonical bytes, and reconstructs
the equal task through the concrete class method.

## Source mapping

- `src/python/projectkoios/tasks/base.py`

## Navigation

- [Module `base`](../index.md)
- [Tasks package](../../index.md)
