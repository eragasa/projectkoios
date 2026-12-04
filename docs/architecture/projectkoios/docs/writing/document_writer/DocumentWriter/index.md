# Class `DocumentWriter`

## Contract

`DocumentWriter` is a
`DataObjectActionizer[DocumentWriteRequest, DocumentWriteResult]`. Its
constructor resolves one existing repository root with `strict=True`, rejects a
nondirectory root, and retains the resolved path as the containment boundary.

The writer does not create target directories, select publication policy, infer
a filename, or infer authorization from model or task state.

## `action()` algorithm

1. `_target()` maps `DocumentFormat` to the required `.json`, `.md`, or `.tex`
   suffix and rejects a mismatch.
2. It joins the `PurePosixPath` request parts beneath the resolved root, requires
   an existing parent directory, and rejects symlink parents, a symlink target,
   or an existing non-file target.
3. `_content()` calls exactly one document projection. JSON must return built-in
   `bytes`; Markdown and TeX must return built-in `str` and are UTF-8 encoded.
4. The projected bytes must end in a newline.
5. `_check_expected_state()` applies create-versus-replace optimistic
   concurrency using the caller's expected SHA-256.
6. `_replace()` creates a temporary file in the target directory, writes all
   bytes, flushes, calls `fsync`, and publishes with `os.replace()`.
7. `action()` returns the relative path, SHA-256 of the published bytes, byte
   count, and whether the target existed before publication.

If temporary-file writing or replacement fails, `_replace()` removes the
temporary path and re-raises the original exception.

## Observable outcomes

| State | Outcome |
| --- | --- |
| New target, no expected digest | Atomically creates target; `replaced_existing` is `False`. |
| Existing file, matching expected digest | Atomically replaces target; `replaced_existing` is `True`. |
| Existing file, no expected digest | Raises `FileExistsError`. |
| Existing file, stale expected digest | Raises `ValueError`. |
| Missing file, expected digest supplied | Raises `FileNotFoundError`. |

## Source mapping

- `src/python/projectkoios/docs/writing/document_writer.py`

## Test mapping

- `tests/projectkoios/docs/writing/test__DocumentWriter.py::test__DocumentWriter__creates_and_replaces_with_reviewed_digest`
- `tests/projectkoios/docs/writing/test__DocumentWriter.py::test__DocumentWriter__rejects_unreviewed_existing_target`
- `tests/projectkoios/docs/writing/test__DocumentWriter.py::test__DocumentWriteRequest__rejects_parent_traversal`

## Navigation

- [Module `document_writer`](../index.md)
- [Writing package](../../index.md)
