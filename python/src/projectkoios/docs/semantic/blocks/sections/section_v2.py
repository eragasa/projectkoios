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
    """Group the closed v2 semantic block union under one section heading."""

    JSON_TYPE: ClassVar[str] = "document_section"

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
        """Return the stable document-section discriminator."""

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate the closed v2 content union and source evidence."""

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
