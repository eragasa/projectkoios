# Package `projectkoios`

## Current responsibility

`projectkoios` is the namespace containing the mothership's current Python
components. The documented slices cover dependency-free serialization,
semantic documents and writing, immutable semantic tasks, line-oriented
chunking, and generic repository identity.

## Navigation

- [Subpackage `projectkoios.serialization`](serialization/index.md)
- [Subpackage `projectkoios.docs`](docs/index.md)
- [Subpackage `projectkoios.tasks`](tasks/index.md)
- [Subpackage `projectkoios.chunking`](chunking/index.md)
- [Subpackage `projectkoios.repository`](repository/index.md)

## Source mapping

- `pyproject.toml` configures namespace-package discovery under `src/python`.
- `src/python/projectkoios/serialization/__init__.py` is the strict JSON
  boundary.
- `src/python/projectkoios/docs/__init__.py` is the semantic-document boundary.
- `src/python/projectkoios/tasks/__init__.py` is the semantic-task boundary.
- `src/python/projectkoios/chunking/__init__.py` is the chunking boundary.
- `src/python/projectkoios/repository/__init__.py` exports generic repository
  identity records.

## Test mapping

- `tests/projectkoios/serialization/`
- `tests/projectkoios/docs/`
- `tests/projectkoios/tasks/`
- `tests/projectkoios/chunking/test_LineChunker.py`
- `tests/projectkoios/repository/base/`
