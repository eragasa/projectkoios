<!-- Generated from specs/json/architecture/projectkoios/validation/python_test_file_names/PythonTestFileNameValidator/index.json. -->

# Class PythonTestFileNameValidator

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/validation/python_test_file_names/PythonTestFileNameValidator/index.json`](../../../../../../specs/json/architecture/projectkoios/validation/python_test_file_names/PythonTestFileNameValidator/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/validation/python_test_file_names/PythonTestFileNameValidator/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.validation.python-test-file-names.validator`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `ab80043ee697f2350f730a45eaaee4b3d210250b23338f60d20533d280cd8d1e`

## Current contract

PythonTestFileNameValidator is a stateless DataObjectActionizer over an explicit immutable path inventory. Each regular non-symlink UTF-8 Python file is parsed with the standard AST. The validator checks the class-owned and artifact-owned filename forms, exact sole Test owner class implied by the filename, absence of module-level collected test functions, and deterministic sorted diagnostics.

The validator does not discover an entire repository, rename files, inspect source-package mirroring, validate test method semantics, or migrate legacy tests. Callers select the files whose naming contract is being admitted or changed.

## Evidence

- `python/test/projectkoios/validation/test__PythonTestFileNameValidator.py` covers all three class-owned filename lengths, artifact ownership, owner mismatch, and prohibited module-level test functions.

## Navigation

- [Module](../index.md)
- [Validation package](../../index.md)
