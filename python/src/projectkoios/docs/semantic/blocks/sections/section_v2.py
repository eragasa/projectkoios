"""Recursive version-two semantic document section."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from projectkoios.tasks.records import (
    DevelopmentTask,
    TaskDecompositionEdge,
    TaskDependencyEdge,
    TaskSourceMaterial,
)

from ...source_reference import SourceReference
from ..code import CodeBlock
from ..diagram import Diagram
from ..lists.bulleted import BulletedList
from ..lists.numbered import NumberedList
from ..paragraph import Paragraph
from ..proof_v2 import ProofV2
from ..table import Table
from ..tagged_display_math import TaggedDisplayMath
from .base import BaseDocumentSection


@dataclass(frozen=True, slots=True, kw_only=True)
class DocumentSectionV2(BaseDocumentSection):
    """Group the closed v2 semantic block union under one section heading.

    Attributes
    ----------
    type
        Stable ``document_section`` discriminator scoped by a v2 root.
    content
        Ordered closed union of shared blocks, tagged displays, v2 proofs,
        nested v2 sections, and canonical Task records.
    source_references
        Evidence spans supporting the section as a whole.

    Notes
    -----
    Identity, title, and optional bibliography invariants are inherited from
    :class:`BaseDocumentSection` without admitting v1 section subclasses.
    """

    JSON_TYPE: ClassVar[str] = "document_section"

    id: str = field(
        metadata={
            "json_schema": {
                "minLength": 1,
                "maxLength": 512,
                "pattern": r"\S",
            }
        }
    )
    title: str = field(
        metadata={
            "json_schema": {
                "minLength": 1,
                "maxLength": 4096,
                "pattern": r"\S",
            }
        }
    )
    type: Literal["document_section"] = "document_section"
    content: tuple[
        Paragraph
        | TaggedDisplayMath
        | ProofV2
        | BulletedList
        | NumberedList
        | Table
        | CodeBlock
        | Diagram
        | DocumentSectionV2
        | TaskSourceMaterial
        | DevelopmentTask
        | TaskDecompositionEdge
        | TaskDependencyEdge,
        ...,
    ] = field(
        default=(),
        metadata={"json_schema": {"maxItems": 16_384}},
    )
    source_references: tuple[SourceReference, ...] = field(
        default=(),
        metadata={"json_schema": {"maxItems": 256}},
    )

    @classmethod
    def record_type(cls) -> str:
        """Return the stable document-section discriminator.

        Returns
        -------
        str
            Exact ``document_section`` wire value interpreted by a v2 root.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate the closed v2 content union and source evidence.

        Raises
        ------
        TypeError
            If content or source references contain unsupported exact types.
        ValueError
            If inherited text validation or tuple cardinality bounds fail.
        """

        super().__post_init__()
        self._validate_tuple(
            value=self.content,
            name="content",
            maximum=16_384,
        )
        supported_types: tuple[type[object], ...] = (
            Paragraph,
            TaggedDisplayMath,
            ProofV2,
            BulletedList,
            NumberedList,
            Table,
            CodeBlock,
            Diagram,
            DocumentSectionV2,
            TaskSourceMaterial,
            DevelopmentTask,
            TaskDecompositionEdge,
            TaskDependencyEdge,
        )
        if any(type(item) not in supported_types for item in self.content):
            raise TypeError("document section v2 contains an unsupported value")
        self._validate_tuple(
            self.source_references,
            name="source_references",
            maximum=256,
        )
        if any(
            type(reference) is not SourceReference
            for reference in self.source_references
        ):
            raise TypeError(
                "source_references must contain SourceReference values"
            )
