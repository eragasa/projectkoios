"""Immutable request for one authorized semantic-document write."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import PurePosixPath

from projectkoios.base import DataObjectActionRequest
from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.document_format import DocumentFormat

_SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")


@dataclass(frozen=True, slots=True)
class DocumentWriteRequest(DataObjectActionRequest):
    """Bind a document projection to one repository-relative target state."""

    document: BaseDocument
    document_format: DocumentFormat
    relative_path: PurePosixPath
    expected_current_sha256: str | None

    def __post_init__(self) -> None:
        if not isinstance(self.document, BaseDocument):
            raise TypeError("document must be BaseDocument")
        if not isinstance(self.document_format, DocumentFormat):
            raise TypeError("document_format must be DocumentFormat")
        if not isinstance(self.relative_path, PurePosixPath):
            raise TypeError("relative_path must be PurePosixPath")
        if self.relative_path.is_absolute() or ".." in self.relative_path.parts:
            raise ValueError("relative_path must remain repository-relative")
        if not self.relative_path.parts:
            raise ValueError("relative_path must not be empty")
        digest = self.expected_current_sha256
        if digest is not None and _SHA256_PATTERN.fullmatch(digest) is None:
            raise ValueError(
                "expected_current_sha256 must be a SHA-256 or None"
            )
