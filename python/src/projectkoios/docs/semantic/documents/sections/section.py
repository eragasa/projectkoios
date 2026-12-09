"""Recursive semantic document section."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar, Literal

from projectkoios.tasks.records import (
    DevelopmentTask,
    TaskDecompositionEdge,
    TaskDependencyEdge,
    TaskSourceMaterial,
)

from ...display_math import DisplayMath
from ...paragraph import Paragraph
from ...proofs.proof import Proof
from ...source_reference import SourceReference
from ..blocks.code import CodeBlock
from ..diagrams.diagram import Diagram
from ..lists.bulleted import BulletedList
from ..lists.numbered import NumberedList
from ..tables.table import Table
from .base import BaseDocumentSection


@dataclass(frozen=True, slots=True, kw_only=True)
class DocumentSection(BaseDocumentSection):
    """Group ordered semantic content under one recursively nested heading."""

    JSON_TYPE: ClassVar[str] = "document_section"

    type: Literal["document_section"] = "document_section"

    content: tuple[
        Paragraph
        | DisplayMath
        | Proof
        | BulletedList
        | NumberedList
        | Table
        | CodeBlock
        | Diagram
        | DocumentSection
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
        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        super().__post_init__()
        self._validate_tuple(self.content, name="content", maximum=16_384)
        supported_types = (
            Paragraph,
            DisplayMath,
            Proof,
            BulletedList,
            NumberedList,
            Table,
            CodeBlock,
            Diagram,
            DocumentSection,
            TaskSourceMaterial,
            DevelopmentTask,
            TaskDecompositionEdge,
            TaskDependencyEdge,
        )
        if any(type(item) not in supported_types for item in self.content):
            raise TypeError("document section contains an unsupported value")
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
