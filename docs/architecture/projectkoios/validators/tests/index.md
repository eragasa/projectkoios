<!-- Generated from specs/json/architecture/projectkoios/validators/tests/index.json. -->

# Subpackage projectkoios.validators.tests

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/validators/tests/index.json`](../../../../../specs/json/architecture/projectkoios/validators/tests/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/validators/tests/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.validators.tests`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `addf7b77512dfa3920b5d2690d878755aff42d8cb057ce1879e9b276de91fa98`

## Current responsibility

The subpackage exposes the Python test filename validation request, result, violation record, and validator. The implementation module is physically named `class.py` as the owner-requested class-validation boundary; consumers import the explicit facade from `projectkoios.validators.tests`.

## Filename contract

- Class-owned modules use `test__ClassName.py`, `test__ClassName__method_name.py`, or `test__ClassName__method_name__slug_name.py`.
- Method and slug segments are optional lowercase snake_case; a slug cannot appear without a method segment.
- The sole top-level owner class is `TestClassName` regardless of optional filename segments.
- Artifact-owned modules retain `test__artifact_name.py` and own `TestArtifactName`.
- Top-level collected test functions and zero or multiple Test owner classes are violations.

## Navigation

- [ValidatePythonTestFileNames](class/ValidatePythonTestFileNames/index.md)
- [Package](../index.md)

## Source mapping

- `src/python/projectkoios/validators/tests/class.py`
- `src/python/projectkoios/validators/tests/__init__.py`
