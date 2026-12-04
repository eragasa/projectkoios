"""Atomic repository-contained semantic-document writer."""

from __future__ import annotations

import hashlib
import os
import tempfile
from pathlib import Path

from projectkoios.base import DataObjectActionizer
from projectkoios.docs.document_format import DocumentFormat
from projectkoios.docs.writing.document_write_request import (
    DocumentWriteRequest,
)
from projectkoios.docs.writing.document_write_result import DocumentWriteResult


class DocumentWriter(
    DataObjectActionizer[DocumentWriteRequest, DocumentWriteResult]
):
    """Write one deterministic projection under optimistic concurrency."""

    __slots__ = ("_repository_root",)

    def __init__(self, *, repository_root: Path) -> None:
        """Create a repository-contained document writer.

        Parameters
        ----------
        repository_root
            Existing directory that bounds every permitted write.

        Raises
        ------
        FileNotFoundError
            ``repository_root`` does not exist.
        ValueError
            ``repository_root`` does not resolve to a directory.
        """
        root = repository_root.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("repository_root must resolve to a directory")
        self._repository_root = root

    def action(self, *, request: DocumentWriteRequest) -> DocumentWriteResult:
        """Atomically write one authorized document projection.

        Parameters
        ----------
        request
            Document, format, repository-relative target, and expected current
            digest reviewed by the caller.

        Returns
        -------
        DocumentWriteResult
            Repository-relative outcome, content digest, byte count, and
            replacement disposition.

        Raises
        ------
        FileExistsError
            The target exists but no reviewed digest was supplied.
        FileNotFoundError
            The target or its required parent state conflicts with the request.
        ValueError
            The path escapes policy, the target changed after review, or the
            projection violates deterministic output requirements.
        TypeError
            The document projection returns an unsupported value type.
        """
        target = self._target(request=request)
        content = self._content(request=request)
        existed = target.exists()
        self._check_expected_state(
            target=target,
            expected=request.expected_current_sha256,
        )
        self._replace(target=target, content=content)
        return DocumentWriteResult(
            relative_path=request.relative_path,
            content_sha256=hashlib.sha256(content).hexdigest(),
            bytes_written=len(content),
            replaced_existing=existed,
        )

    def _target(self, *, request: DocumentWriteRequest) -> Path:
        expected_suffix = {
            DocumentFormat.JSON: ".json",
            DocumentFormat.MARKDOWN: ".md",
            DocumentFormat.TEX: ".tex",
        }[request.document_format]
        if request.relative_path.suffix != expected_suffix:
            raise ValueError(
                f"relative_path suffix must be {expected_suffix!r} for "
                f"{request.document_format.to_wire()}"
            )

        target = self._repository_root.joinpath(*request.relative_path.parts)
        parent = target.parent
        if not parent.is_dir():
            raise FileNotFoundError("document target parent must already exist")

        cursor = parent
        while cursor != self._repository_root:
            if cursor.is_symlink():
                raise ValueError("document target parent must not be a symlink")
            cursor = cursor.parent
        if target.is_symlink():
            raise ValueError("document target must not be a symlink")
        if target.exists() and not target.is_file():
            raise ValueError("document target must be a regular file")
        return target

    @staticmethod
    def _content(*, request: DocumentWriteRequest) -> bytes:
        if request.document_format is DocumentFormat.JSON:
            content = request.document.to_json()
            if type(content) is not bytes:
                raise TypeError("JSON projections must return built-in bytes")
        else:
            text = (
                request.document.to_md()
                if request.document_format is DocumentFormat.MARKDOWN
                else request.document.to_tex()
            )
            if type(text) is not str:
                raise TypeError("text projections must return built-in str")
            content = text.encode("utf-8")
        if not content.endswith(b"\n"):
            raise ValueError("document projections must end with one newline")
        return content

    @staticmethod
    def _check_expected_state(*, target: Path, expected: str | None) -> None:
        if not target.exists():
            if expected is not None:
                raise FileNotFoundError(
                    "document target does not exist for expected digest"
                )
            return
        if expected is None:
            raise FileExistsError(
                "document target exists but no expected digest was supplied"
            )
        observed = hashlib.sha256(target.read_bytes()).hexdigest()
        if observed != expected:
            raise ValueError("document target changed since it was reviewed")

    @staticmethod
    def _replace(*, target: Path, content: bytes) -> None:
        descriptor, temporary_name = tempfile.mkstemp(
            dir=target.parent,
            prefix=f".{target.name}.",
            suffix=".tmp",
        )
        temporary = Path(temporary_name)
        try:
            with os.fdopen(descriptor, "wb") as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, target)
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
