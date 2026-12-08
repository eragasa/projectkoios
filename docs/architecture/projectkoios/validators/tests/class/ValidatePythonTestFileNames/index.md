<!-- Generated from specs/json/architecture/projectkoios/validators/tests/class/ValidatePythonTestFileNames/index.json. -->

# Class ValidatePythonTestFileNames

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/validators/tests/class/ValidatePythonTestFileNames/index.json`](../../../../../../../specs/json/architecture/projectkoios/validators/tests/class/ValidatePythonTestFileNames/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/validators/tests/class/ValidatePythonTestFileNames/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.validators.tests.class.validate-python-test-file-names`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `b1f85546f7b8e583310ebd65b1d7fccfd5af59b680b29f27019f12c865272bd5`

## Current contract

ValidatePythonTestFileNames is a stateless DataObjectActionizer over an explicit immutable path inventory. Each regular non-symlink UTF-8 Python file is parsed with the standard AST. The validator checks the class-owned and artifact-owned filename forms, exact sole Test owner class implied by the filename, absence of module-level collected test functions, and deterministic sorted diagnostics.

The validator does not discover an entire repository, rename files, inspect source-package mirroring, validate test method semantics, or migrate legacy tests. Callers select the files whose naming contract is being admitted or changed.

## Evidence

- `tests/projectkoios/validators/tests/test__ValidatePythonTestFileNames.py` covers all three class-owned filename lengths, artifact ownership, owner mismatch, and prohibited module-level test functions.

## Navigation

- [Module](../index.md)
- [Tests package](../../index.md)
