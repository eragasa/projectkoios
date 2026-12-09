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

from ...source_reference import SourceReference
from ..code import CodeBlock
from ..diagram import Diagram
from ..display_math import DisplayMath
from ..lists.bulleted import BulletedList
from ..lists.numbered import NumberedList
from ..paragraph import Paragraph
from ..proof import Proof
from ..table import Table
from .base import BaseDocumentSection


@dataclass(frozen=True, slots=True, kw_only=True)
class DocumentSection(BaseDocumentSection):
    """Group ordered semantic blocks under one recursive section heading.

    Attributes
    ----------
    type
        Stable ``document_section`` wire discriminator.
    content
        Ordered closed union of semantic blocks, nested sections, and
        canonical Task records.
    source_references
        Evidence spans supporting the section as a whole.

    Notes
    -----
    Identity, title, and optional local bibliography are inherited from
    :class:`BaseDocumentSection`.
    """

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
        """Return the stable document-section discriminator.

        Returns
        -------
        str
            Exact ``document_section`` wire value.
        """

        return cls.JSON_TYPE

    def __post_init__(self) -> None:
        """Validate the closed content union and source evidence.

        Raises
        ------
        TypeError
            If content or source-reference members have unsupported types.
        ValueError
            If a tuple exceeds its cardinality bound.
        """

        super().__post_init__()
        self._validate_tuple(
            value=self.content,
            name="content",
            maximum=16_384,
        )
        # Exact concrete types keep the recursive algebra closed and prevent
        # unreviewed subclasses from silently extending the wire contract.
        supported_types: tuple[type[object], ...] = (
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
