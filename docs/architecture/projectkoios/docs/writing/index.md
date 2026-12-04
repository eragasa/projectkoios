# Subpackage `projectkoios.docs.writing`

## Current responsibility

The subpackage owns explicit request, result, and action boundaries for writing
one deterministic semantic-document projection beneath an existing repository
root. Callers authorize the target format, repository-relative path, and
expected current content identity. The writer validates that authorization and
publishes through same-directory atomic replacement.

## Public symbol map

| Public symbol | Fields or operation | Implementation behavior and invariants |
| --- | --- | --- |
| `DocumentWriteRequest` | `document`, `document_format`, `relative_path`, `expected_current_sha256` | Frozen `DataObjectActionRequest`. Requires a `BaseDocument`, `DocumentFormat`, and nonempty relative `PurePosixPath` without `..`. The optional expected digest must be exactly 64 lowercase hexadecimal characters. |
| `DocumentWriteResult` | `relative_path`, `content_sha256`, `bytes_written`, `replaced_existing` | Frozen `DataObjectActionResult`. Revalidates the safe relative path, exact lowercase SHA-256, nonnegative built-in integer byte count, and built-in boolean replacement flag. |
| `DocumentWriter` | `action(request=...)` | `DataObjectActionizer` that resolves one repository root, validates target policy and optimistic concurrency, selects and validates the projection, then atomically replaces the target. |

## Request authorization semantics

`expected_current_sha256` distinguishes creation from reviewed replacement:

| Target state | Expected digest | Result |
| --- | --- | --- |
| Missing | `None` | Creation is permitted. |
| Missing | Digest supplied | `FileNotFoundError`; reviewed state is absent. |
| Existing regular file | `None` | `FileExistsError`; unreviewed replacement is forbidden. |
| Existing regular file | Matching digest | Replacement is permitted. |
| Existing regular file | Stale digest | `ValueError`; target changed after review. |

The request does not itself perform authorization or I/O. It is the immutable
record of a caller's already-reviewed intent.

## Writer flow

```text
DocumentWriteRequest
  -> resolve and validate target beneath repository root
  -> require suffix matching DocumentFormat
  -> render document projection
  -> require built-in bytes/str and terminal newline
  -> compare expected current SHA-256
  -> write same-directory temporary file
  -> flush and fsync temporary file
  -> os.replace(temporary, target)
  -> DocumentWriteResult
```

Projection selection is exact:

| `DocumentFormat` | Required suffix | Document method | Encoded content |
| --- | --- | --- | --- |
| `JSON` | `.json` | `to_json()` | Must already be built-in `bytes`. |
| `MARKDOWN` | `.md` | `to_md()` | Must be built-in `str`, encoded as UTF-8. |
| `TEX` | `.tex` | `to_tex()` | Must be built-in `str`, encoded as UTF-8. |

All projections must end in a newline. The result digest and byte count describe
the exact bytes written, and `replaced_existing` records target existence before
publication.

## Containment and filesystem invariants

The constructor resolves `repository_root` with `strict=True` and requires a
directory. The writer does not create target parents. Each target parent must
already exist, every parent between target and repository root must not be a
symlink, the target must not be a symlink, and an existing target must be a
regular file. The request's `PurePosixPath` rejects absolute paths and `..`
before filesystem resolution.

Temporary files are created beside the target so `os.replace()` remains an
atomic same-filesystem publication operation. On any failure after temporary
creation, the temporary file is removed before the exception is propagated.

## Error contract

| Condition | Result |
| --- | --- |
| Missing or nondirectory repository root | `FileNotFoundError` or `ValueError` |
| Absolute, empty, or parent-traversing request path | `ValueError` |
| Wrong suffix for selected format | `ValueError` |
| Missing target parent | `FileNotFoundError` |
| Symlink parent/target or non-file existing target | `ValueError` |
| Existing target without reviewed digest | `FileExistsError` |
| Missing target with supplied digest | `FileNotFoundError` |
| Existing target with stale digest | `ValueError` |
| Wrong projection runtime type | `TypeError` |
| Projection missing terminal newline | `ValueError` |

## Test evidence

| Test | Covered contracts |
| --- | --- |
| `tests/projectkoios/docs/writing/test__DocumentWriter.py::test__DocumentWriter__creates_and_replaces_with_reviewed_digest` | Request flow, creation, matching-digest replacement, Markdown projection, result path, result digest, and replacement flag. |
| `tests/projectkoios/docs/writing/test__DocumentWriter.py::test__DocumentWriter__rejects_unreviewed_existing_target` | Existing-target optimistic-concurrency guard. |
| `tests/projectkoios/docs/writing/test__DocumentWriter.py::test__DocumentWriteRequest__rejects_parent_traversal` | Repository-relative request-path invariant. |

## Navigation

- [Module `document_writer`](document_writer/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/docs/writing/document_write_request.py`
- `src/python/projectkoios/docs/writing/document_write_result.py`
- `src/python/projectkoios/docs/writing/document_writer.py`
