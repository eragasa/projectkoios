"""Immutable result of one semantic-document write."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import PurePosixPath

from projectkoios.base import DataObjectActionResult

_SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")


@dataclass(frozen=True, slots=True)
class DocumentWriteResult(DataObjectActionResult):
    """Report the exact repository-relative write outcome."""

    relative_path: PurePosixPath
    content_sha256: str
    bytes_written: int
    replaced_existing: bool

    def __post_init__(self) -> None:
        if not isinstance(self.relative_path, PurePosixPath):
            raise TypeError("relative_path must be PurePosixPath")
        if self.relative_path.is_absolute() or ".." in self.relative_path.parts:
            raise ValueError("relative_path must remain repository-relative")
        if _SHA256_PATTERN.fullmatch(self.content_sha256) is None:
            raise ValueError("content_sha256 must be a lowercase SHA-256")
        if type(self.bytes_written) is not int or self.bytes_written < 0:
            raise ValueError("bytes_written must be a nonnegative integer")
        if type(self.replaced_existing) is not bool:
            raise TypeError("replaced_existing must be a built-in bool")
