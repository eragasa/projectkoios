<!-- Generated from specs/json/architecture/projectkoios/validation/python_test_file_names/index.json. -->

# Module projectkoios.validation.python_test_file_names

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/validation/python_test_file_names/index.json`](../../../../../specs/json/architecture/projectkoios/validation/python_test_file_names/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/validation/python_test_file_names/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.validation.python-test-file-names`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `830754f9b90842c40ad32f9ee0b515cf5829a939ebb54c45c74250fd7590f248`

## Public contract map

| Symbol | Responsibility |
| --- | --- |
| `PythonTestFileNameViolation` | One path and deterministic naming diagnostic. |
| `PythonTestFileNameValidationRequest` | Explicit unique tuple of caller-selected Path values. |
| `PythonTestFileNameValidationResult` | Correlated sorted violations and derived valid property. |
| `PythonTestFileNameValidator` | AST-backed filename and sole owner-class Actionizer. |

## Navigation

- [Validator](PythonTestFileNameValidator/index.md)
- [Validation package](../index.md)

## Source mapping

- `python/src/projectkoios/validation/python_test_file_names.py`
