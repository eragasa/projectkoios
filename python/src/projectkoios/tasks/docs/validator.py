"""Validation of authoritative structured development-task documents."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentRenderingContext,
    DocumentType,
)
from projectkoios.docs.validator import (
    JsonDocumentValidator,
    ValidatedJsonDocument,
)
from projectkoios.tasks.docs.index import TasksDocumentIndex
from projectkoios.tasks.records import TaskSourceMaterial


@dataclass(frozen=True, slots=True)
class ValidatedTasksDocument:
    """Bind one validated task document to exact authoritative bytes.

    Parameters
    ----------
    document
        Reconstructed semantic task document with correlated graph invariants.
    source_bytes
        Exact authoritative JSON bytes used for validation and hashing.
    context
        Configuration-derived source, output, and render-command metadata.
    """

    document: TasksDocumentIndex
    source_bytes: bytes
    context: DocumentRenderingContext


class TasksDocumentValidator:
    """Validate one authoritative development-task source.

    Parameters
    ----------
    repository_root
        Active checkout containing the configured schema and source materials.
    family
        Configured Tasks family owning schema and path rules.
    source_path
        Authoritative task JSON source selected for validation.
    """

    __slots__ = ("_context", "_json_validator", "_repository_root")

    def __init__(
        self,
        *,
        repository_root: Path,
        family: DocumentFamily,
        source_path: Path,
    ) -> None:
        """Construct strict configured task validation.

        Parameters
        ----------
        repository_root
            Active checkout containing all repository-relative task evidence.
        family
            Configured family whose document type must be ``tasks``.
        source_path
            Selected authoritative JSON source beneath the family root.
        """

        if family.document_type is not DocumentType.TASKS:
            raise ValueError("task validator requires a tasks document type")
        self._repository_root = repository_root.resolve()
        self._context = family.rendering_context(
            repository_root=repository_root,
            source_path=source_path,
        )
        self._json_validator = JsonDocumentValidator(
            schema_path=repository_root / str(family.schema_path),
            source_path=source_path,
        )

    def validate(self) -> ValidatedTasksDocument:
        """Return the validated task document and exact source bytes.

        Returns
        -------
        ValidatedTasksDocument
            Correlated semantic document, authoritative bytes, and context.

        Raises
        ------
        ValueError
            Semantic graph invariants or source-material evidence is invalid.
        """

        validated: ValidatedJsonDocument = self._json_validator.validate()
        document: TasksDocumentIndex = TasksDocumentIndex.from_json(
            validated.source_bytes
        )
        self._validate_source_materials(document=document)
        return ValidatedTasksDocument(
            document=document,
            source_bytes=validated.source_bytes,
            context=self._context,
        )

    def _validate_source_materials(
        self,
        *,
        document: TasksDocumentIndex,
    ) -> None:
        """Verify every declared repository source against exact bytes.

        Parameters
        ----------
        document
            Reconstructed task document whose source evidence is checked.
        """

        for source in document.source_materials:
            self._validate_source_material(source=source)

    def _validate_source_material(self, *, source: TaskSourceMaterial) -> None:
        """Verify one contained regular file and its declared digest.

        Parameters
        ----------
        source
            Declared repository-relative requirements source.
        """

        relative_path: PurePosixPath = PurePosixPath(source.repository_path)
        if relative_path.is_absolute() or ".." in relative_path.parts:
            raise ValueError("task source path must be repository-relative")
        source_path: Path = self._repository_root.joinpath(
            *relative_path.parts
        )
        if source_path.is_symlink() or not source_path.is_file():
            raise ValueError("task source must be a regular non-symlinked file")
        resolved_source: Path = source_path.resolve()
        if not resolved_source.is_relative_to(self._repository_root):
            raise ValueError("task source must remain inside the repository")
        source_bytes: bytes = source_path.read_bytes()
        source_sha256: str = hashlib.sha256(source_bytes).hexdigest()
        if len(source_bytes) != source.byte_count:
            raise ValueError("task source byte_count does not match source")
        if source_sha256 != source.sha256:
            raise ValueError("task source sha256 does not match source")
