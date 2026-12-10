"""Compose one validated repository Tasks source as a semantic transcript."""

from __future__ import annotations

import hashlib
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
from projectkoios.docs.semantic.blocks.paragraph import Paragraph
from projectkoios.docs.semantic.blocks.sections.section import DocumentSection
from projectkoios.docs.semantic.source_reference import SourceReference
from projectkoios.docs.semantic.text import Text
from projectkoios.docs.semantic.transcript import SemanticTranscript
from projectkoios.docs.validator import JsonDocumentValidator
from projectkoios.repository.base import RepositoryWorktree
from projectkoios.tasks.docs.validator import TasksDocumentValidator

_CONFIGURATION_PATH = PurePosixPath(
    "specs/json/document-families/configuration.json"
)
_CONFIGURATION_SCHEMA_PATH = PurePosixPath(
    "specs/json/document-families/schema/v0/schema.json"
)
_TASK_SOURCE_ROOT = PurePosixPath("specs/json/tasks")
_PROJECTION_VERSION = "repository-task-transcript:v1"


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
        source_sha256 = hashlib.sha256(validated.source_bytes).hexdigest()
        source_identity = (
            "urn:projectkoios:repository-source:sha256:" + source_sha256
        )
        span_id = f"{request.source_path.as_posix()}#whole-file"
        source_reference = SourceReference(
            source_identity=source_identity,
            span_id=span_id,
        )
        transcript_digest = hashlib.sha256(
            (
                f"{_PROJECTION_VERSION}\0{source_identity}\0"
                f"{validated.document.document_id}"
            ).encode()
        ).hexdigest()
        transcript_identity = (
            "urn:projectkoios:repository-task-transcript:sha256:"
            + transcript_digest
        )
        document = validated.document
        sections: list[DocumentSection] = [
            DocumentSection(
                id="task-document-scope",
                title="Task document scope",
                content=(
                    Paragraph(
                        content=(
                            Text(
                                value=(
                                    f"{document.title}. {document.purpose} "
                                    f"Source document {document.document_id} "
                                    f"version {document.document_version} has "
                                    f"status {document.status}."
                                )
                            ),
                        ),
                        source_references=(source_reference,),
                    ),
                ),
                source_references=(source_reference,),
            ),
            DocumentSection(
                id="requirements-sources",
                title="Requirements sources",
                content=document.source_materials,
                source_references=(source_reference,),
            ),
            DocumentSection(
                id="tasks",
                title="Tasks",
                content=document.tasks,
                source_references=(source_reference,),
            ),
        ]
        if document.decomposition_edges:
            sections.append(
                DocumentSection(
                    id="decomposition",
                    title="Decomposition",
                    content=document.decomposition_edges,
                    source_references=(source_reference,),
                )
            )
        if document.dependency_edges:
            sections.append(
                DocumentSection(
                    id="dependencies",
                    title="Dependencies",
                    content=document.dependency_edges,
                    source_references=(source_reference,),
                )
            )
        transcript = SemanticTranscript(
            id=transcript_identity,
            title=document.title,
            sections=tuple(sections),
            source_identity=source_identity,
            transcript_identity=transcript_identity,
            provenance=(source_reference,),
            source_span_ids=(span_id,),
            complete=False,
            limitations=(
                "This diagnostic projection preserves canonical Task records "
                "and graph edges but does not authorize execution, acceptance, "
                "publication, or release.",
                "Provenance currently identifies one whole-file source span "
                "rather than member-level byte ranges.",
            ),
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
