"""Compose one validated repository Tasks source as a semantic transcript."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from projectkoios.base import (
    DataObjectActionizer,
    DataObjectActionRequest,
    DataObjectActionResult,
)
from projectkoios.docs.configuration import (
    DocumentFamilyConfiguration,
    DocumentFamilyName,
)
from projectkoios.docs.semantic.transcript import SemanticTranscript
from projectkoios.docs.validator import JsonDocumentValidator
from projectkoios.repository.base import RepositoryWorktree
from projectkoios.repository.console.projection import (
    compose_repository_task_transcript,
)
from projectkoios.tasks.docs.validator import TasksDocumentValidator

_CONFIGURATION_PATH = PurePosixPath(
    "specs/json/document-families/configuration.json"
)
_CONFIGURATION_SCHEMA_PATH = PurePosixPath(
    "specs/json/document-families/schema/v0/schema.json"
)
_TASK_SOURCE_ROOT = PurePosixPath("specs/json/tasks")


@dataclass(frozen=True, slots=True, kw_only=True)
class RepositoryTaskTranscriptRequest(DataObjectActionRequest):
    """Select one contained Tasks source from a repository worktree."""

    worktree: RepositoryWorktree
    source_path: PurePosixPath

    def __post_init__(self) -> None:
        if type(self.worktree) is not RepositoryWorktree:
            raise TypeError("worktree must be RepositoryWorktree")
        if type(self.source_path) is not PurePosixPath:
            raise TypeError("source_path must be PurePosixPath")
        if (
            self.source_path.is_absolute()
            or ".." in self.source_path.parts
            or not self.source_path.is_relative_to(_TASK_SOURCE_ROOT)
            or self.source_path.suffix != ".json"
            or "schema" in self.source_path.parts
        ):
            raise ValueError(
                "source_path must name one Tasks JSON source beneath "
                "specs/json/tasks"
            )


@dataclass(frozen=True, slots=True, kw_only=True)
class RepositoryTaskTranscriptResult(DataObjectActionResult):
    """Return exact source identity and its diagnostic semantic transcript."""

    source_sha256: str
    transcript: SemanticTranscript

    def __post_init__(self) -> None:
        if (
            type(self.source_sha256) is not str
            or len(self.source_sha256) != 64
            or any(
                character not in "0123456789abcdef"
                for character in self.source_sha256
            )
        ):
            raise ValueError("source_sha256 must be lowercase hexadecimal")
        if type(self.transcript) is not SemanticTranscript:
            raise TypeError("transcript must be SemanticTranscript")


class RepositoryTaskTranscriptComposer(
    DataObjectActionizer[
        RepositoryTaskTranscriptRequest,
        RepositoryTaskTranscriptResult,
    ]
):
    """Validate one Tasks source and preserve its canonical records in order."""

    __slots__ = ()

    def action(
        self, *, request: RepositoryTaskTranscriptRequest
    ) -> RepositoryTaskTranscriptResult:
        """Return a deterministic incomplete transcript of one Tasks source."""

        root = request.worktree.root.expanduser().resolve()
        if not root.is_dir():
            raise ValueError("repository worktree root must be a directory")
        source_path = root.joinpath(*request.source_path.parts)
        if source_path.is_symlink() or not source_path.is_file():
            raise ValueError("task source must be a regular non-symlinked file")
        resolved_source = source_path.resolve()
        if not resolved_source.is_relative_to(root):
            raise ValueError("task source must remain inside the worktree")
        configuration = _configuration(root=root)
        family = configuration.require(name=DocumentFamilyName.TASKS)
        validated = TasksDocumentValidator(
            repository_root=root,
            family=family,
            source_path=source_path,
        ).validate()
        source_sha256, transcript = compose_repository_task_transcript(
            document=validated.document,
            source_bytes=validated.source_bytes,
            source_path=request.source_path,
        )
        return RepositoryTaskTranscriptResult(
            source_sha256=source_sha256,
            transcript=transcript,
        )


def _configuration(*, root: Path) -> DocumentFamilyConfiguration:
    validated = JsonDocumentValidator(
        schema_path=root.joinpath(*_CONFIGURATION_SCHEMA_PATH.parts),
        source_path=root.joinpath(*_CONFIGURATION_PATH.parts),
    ).validate()
    return DocumentFamilyConfiguration.from_mapping(values=validated.values)
