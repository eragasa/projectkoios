"""Validation of authoritative structured architecture documents."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import cast

from projectkoios.architecture.docs.index import ArchitectureDocumentIndex
from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentRenderingContext,
    DocumentType,
)
from projectkoios.docs.validator import (
    JsonDocumentValidator,
    ValidatedJsonDocument,
)
from projectkoios.serialization.typed_values import SerializableValue


@dataclass(frozen=True, slots=True)
class ValidatedArchitectureDocument:
    """Bind one validated architecture mapping to exact source bytes.

    Parameters
    ----------
    document
        Reconstructed semantic Architecture document.
    source_bytes
        Exact authoritative JSON bytes used for validation and hashing.
    """

    document: ArchitectureDocumentIndex
    source_bytes: bytes
    context: DocumentRenderingContext


class ArchitectureDocumentValidator:
    """Validate one authoritative structured-architecture source.

    Parameters
    ----------
    repository_root
        Root directory owning the declared architecture source.
    family
        Configured architecture family owning schema and path rules.
    source_path
        Authoritative architecture JSON source selected for validation.
    """

    __slots__ = ("_context", "_json_validator")

    def __init__(
        self,
        *,
        repository_root: Path,
        family: DocumentFamily,
        source_path: Path,
    ) -> None:
        if family.document_type is not DocumentType.ARCHITECTURE:
            raise ValueError(
                "architecture validator requires an architecture document type"
            )
        self._context = family.rendering_context(
            repository_root=repository_root,
            source_path=source_path,
        )
        self._json_validator = JsonDocumentValidator(
            schema_path=repository_root / str(family.schema_path),
            source_path=source_path,
        )

    def validate(self) -> ValidatedArchitectureDocument:
        """Return a validated architecture mapping and exact source bytes.

        Returns
        -------
        ValidatedArchitectureDocument
            Correlated architecture mapping and authoritative bytes.

        """

        return self._validated_document(
            validated=self._json_validator.validate()
        )

    def validate_bytes(
        self, *, source_bytes: bytes
    ) -> ValidatedArchitectureDocument:
        """Validate candidate bytes without modifying the source repository."""

        return self._validated_document(
            validated=self._json_validator.validate_bytes(
                source_bytes=source_bytes
            )
        )

    def _validated_document(
        self, *, validated: ValidatedJsonDocument
    ) -> ValidatedArchitectureDocument:
        return ValidatedArchitectureDocument(
            document=ArchitectureDocumentIndex.from_dict(
                cast(
                    Mapping[str, SerializableValue],
                    validated.values,
                )
            ),
            source_bytes=validated.source_bytes,
            context=self._context,
        )
